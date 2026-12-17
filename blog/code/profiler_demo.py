# profiler_demo.py
import torch
import torch.nn as nn
from torch.profiler import (
    profile, schedule, ProfilerActivity, record_function,
    tensorboard_trace_handler, supported_activities,
)

device = "cuda" if torch.cuda.is_available() else "cpu"

model = nn.Sequential(
    nn.Linear(1024, 4096), nn.ReLU(),
    nn.Linear(4096, 4096), nn.ReLU(),
    nn.Linear(4096, 10),
).to(device)

activities = [a for a in (ProfilerActivity.CPU, ProfilerActivity.CUDA)
              if a in supported_activities()]
sort_key = "self_cuda_time_total" if device == "cuda" else "self_cpu_time_total"

# ---------------------------------------------------------------
# 1) Inference: profile one forward pass
# ---------------------------------------------------------------
model.eval()
x = torch.randn(256, 1024, device=device)

with torch.inference_mode():
    model(x)  # warm-up outside the profiler (lazy init, cuBLAS handles, etc.)

    with profile(
        activities=activities,
        record_shapes=True,    # lets key_averages group by input shape
        profile_memory=True,   # tensor alloc/free per op
        with_flops=True,       # FLOP estimates for matmul / conv2d
    ) as prof:
        with record_function("inference_forward"):
            model(x)

print("=== Inference: top ops ===")
print(prof.key_averages().table(sort_by=sort_key, row_limit=10))

print("=== Inference: grouped by input shape ===")
print(prof.key_averages(group_by_input_shape=True)
          .table(sort_by="cpu_time_total", row_limit=8))

prof.export_chrome_trace("inference_trace.json")  # open in chrome://tracing or ui.perfetto.dev

# ---------------------------------------------------------------
# 2) Training: profile a few steps of a loop with a schedule
# ---------------------------------------------------------------
model.train()
opt = torch.optim.SGD(model.parameters(), lr=1e-3)
loss_fn = nn.CrossEntropyLoss()

def trace_handler(p):
    # called each time a cycle hits RECORD_AND_SAVE
    print(f"=== Training cycle done (step {p.step_num}) ===")
    print(p.key_averages().table(sort_by=sort_key, row_limit=10))
    tensorboard_trace_handler("./tb_logs")(p)  # also write a TensorBoard trace

# skip 1 step, warm up 1, record 3; repeat twice -> 10 steps total
sched = schedule(wait=1, warmup=1, active=3, repeat=2)

with profile(
    activities=activities,
    schedule=sched,
    on_trace_ready=trace_handler,
    profile_memory=True,
    with_stack=True,   # Python source lines (replaces the deprecated with_modules)
) as prof:
    for step in range(10):
        xb = torch.randn(128, 1024, device=device)
        yb = torch.randint(0, 10, (128,), device=device)

        with record_function("forward"):
            loss = loss_fn(model(xb), yb)
        with record_function("backward"):
            opt.zero_grad(set_to_none=True)
            loss.backward()
        with record_function("optimizer_step"):
            opt.step()

        prof.step()  # tells the schedule a new iteration has begun
