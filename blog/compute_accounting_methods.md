# Compute Accounting Methods

16 December 2026

Up today: an overview of Slurm and its accounting primitives, and PyTorch's profiler for training and inference.

## Getting my hands dirty

After a few posts that have largely established the landscape in which models are trained, run, and can be measured, it's time to get into some documentation, code, and tooling! These are largely still introductory explorations but it's nice to dig into the deepest details yet. Today's topics provide more ground truth about what models are doing - Slurm's provided accounting plugin, and PyTorch's profiler. (A previous post mentioned PyTorch profiling is most useful for inference, but it seems suitable for training as well.)

## Slurm

While compute orchestration isn't the focus of my interest, it's worth laying out the basics of what Slurm is. [Slurm](https://slurm.schedmd.com/overview.html) is a compute workload manager, allowing users to be allocated compute resources (nodes grouped into partitions) and set up jobs (made of job steps) on a cluster. Slurm runs with a `slurmctld` daemon that governs the cluster's nodes, each of which running their own `slurmd` daemon which does the work. Optional tools include [`slurmdbd`](https://slurm.schedmd.com/slurmdbd.html) - a database tool, `slurmrestd` - a REST API, and others. `slurmdbd` is particularly useful for storing...

### Accounting Storage records

The [Accounting Storage plugin](https://slurm.schedmd.com/accounting.html) can be configured with slurmdbd or file storage to store records of the jobs/job steps run on the cluster. The [`sacct`](https://slurm.schedmd.com/sacct.html) and [`sstat`](https://slurm.schedmd.com/sstat.html) tools can then report these records for compute accounting. Within these jobs/job steps - tasks are the primary unit of compute against which resource usage is measured, which can include invocations of multiple processes. The records themselves detail usage against [Trackable RESources (TRES)](https://slurm.schedmd.com/tres.html), collected at a given interval in raw or aggregated form. Usage is reported for CPU, memory, interconnect, GPU, I/O, energy, and more.

I'd like to revisit the code some later, I'd be very interested to see how these records are collected from the nodes, processed, and stored - as this parallels some of what my team and I do in my day to day (usage/billing/accounting, etc).

## PyTorch Profiler

The PyTorch profiler is documented [here](https://docs.pytorch.org/docs/2.15/profiler.html) and after taking some basic notes about the API, I prompted Claude for a basic example in code ([`profiler_demo.py`](https://github.com/flynndcs/site/blob/main/blog/code/profiler_demo.py)) so I could first examine the outputs of the profiler to see its value for compute accounting. I was able to get both a detailed stdout breakdown of the operations in both a training run and an inference run, as well as JSON output for use with [Perfetto](https://ui.perfetto.dev). Feel free to open [`inference_trace.json`](https://github.com/flynndcs/site/blob/main/blog/code/inference_trace.json) there (the training traces are in [`tb_logs/`](https://github.com/flynndcs/site/tree/main/blog/code/tb_logs)), and see the appendix for the terminal output.

What stands out: the `aten::` ops are PyTorch's C++ tensor operations ([ATen](https://github.com/pytorch/pytorch/tree/main/aten) stands for "A Tensor Library"). I'm encouraged that we can see operations "close to the metal" past what PyTorch defines - `aten::addmm` and `aten::mm` appear strongly which are the matrix multiplication operations. I'd imagine the difference in proportions here could be instructive for how to classify model runs split between training and inference.

## References

- Perfetto. (n.d.). *What is Perfetto?* Perfetto Tracing Docs. https://perfetto.dev/docs/
- PyTorch. (n.d.). *ATen* [Computer software]. GitHub. https://github.com/pytorch/pytorch/tree/main/aten
- PyTorch. (2026). *torch.profiler* (Version 2.15) [Documentation]. https://docs.pytorch.org/docs/2.15/profiler.html
- SchedMD. (n.d.). *Accounting and resource limits*. Slurm Workload Manager. https://slurm.schedmd.com/accounting.html
- SchedMD. (n.d.). *Overview*. Slurm Workload Manager. https://slurm.schedmd.com/overview.html
- SchedMD. (n.d.). *sacct*. Slurm Workload Manager. https://slurm.schedmd.com/sacct.html
- SchedMD. (n.d.). *slurmdbd*. Slurm Workload Manager. https://slurm.schedmd.com/slurmdbd.html
- SchedMD. (n.d.). *sstat*. Slurm Workload Manager. https://slurm.schedmd.com/sstat.html
- SchedMD. (n.d.). *Trackable RESources (TRES)*. Slurm Workload Manager. https://slurm.schedmd.com/tres.html

## Appendix

PyTorch profiler terminal output:

```
$ uv run --python 3.12 --with torch --with tensorboard \
  --extra-index-url https://download.pytorch.org/whl/cpu \
  python profiler_demo.py
USDT:<timestamp> <pid>:<tid> SyncActivityProfilerHandler.cpp:39] profiler_start
USDT:<timestamp> <pid>:<tid> SyncActivityProfilerHandler.cpp:48] profiler_stop
=== Inference: top ops ===
----------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
                  Name    Self CPU %      Self CPU   CPU total %     CPU total  CPU time avg       CPU Mem  Self CPU Mem    # of Calls  Total GFLOPs  
----------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
           aten::addmm        93.17%      37.432ms        96.90%      38.931ms      12.977ms       8.01 MB       8.01 MB             3        10.758  
           aten::copy_         3.68%       1.480ms         3.68%       1.480ms     493.306us           0 B           0 B             3            --  
       aten::clamp_min         2.09%     841.296us         2.09%     841.296us     420.648us       8.00 MB       8.00 MB             2            --  
     inference_forward         0.71%     283.785us       100.00%      40.175ms      40.175ms           0 B     -16.01 MB             1            --  
          aten::linear         0.12%      46.725us        97.18%      39.042ms      13.014ms       8.01 MB           0 B             3            --  
       aten::transpose         0.07%      30.101us         0.10%      41.770us      13.923us           0 B           0 B             3            --  
               aten::t         0.06%      23.111us         0.16%      64.881us      21.627us           0 B           0 B             3            --  
          aten::expand         0.04%      15.246us         0.04%      17.193us       5.731us           0 B           0 B             3            --  
      aten::as_strided         0.03%      13.616us         0.03%      13.616us       2.269us           0 B           0 B             6            --  
            aten::relu         0.02%       7.526us         2.11%     848.822us     424.411us       8.00 MB           0 B             2            --  
----------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
Self CPU time total: 40.175ms

=== Inference: grouped by input shape ===
----------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  -----------------------------------------------  ------------  
                  Name    Self CPU %      Self CPU   CPU total %     CPU total  CPU time avg       CPU Mem  Self CPU Mem    # of Calls                                     Input Shapes  Total MFLOPs  
----------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  -----------------------------------------------  ------------  
     inference_forward         0.71%     283.785us       100.00%      40.175ms      40.175ms           0 B     -16.01 MB             1                                               []            --  
          aten::linear         0.04%      16.696us        77.16%      30.999ms      30.999ms       4.00 MB           0 B             1              [[256, 4096], [4096, 4096], [4096]]            --  
           aten::addmm        74.49%      29.926ms        77.07%      30.964ms      30.964ms       4.00 MB       4.00 MB             1      [[4096], [256, 4096], [4096, 4096], [], []]      8589.935  
          aten::linear         0.04%      16.900us        18.96%       7.617ms       7.617ms       4.00 MB           0 B             1              [[256, 1024], [4096, 1024], [4096]]            --  
           aten::addmm        17.74%       7.129ms        18.85%       7.573ms       7.573ms       4.00 MB       4.00 MB             1      [[4096], [256, 1024], [1024, 4096], [], []]      2147.484  
           aten::copy_         3.66%       1.470ms         3.66%       1.470ms     735.067us           0 B           0 B             2                   [[256, 4096], [256, 4096], []]            --  
            aten::relu         0.02%       7.526us         2.11%     848.822us     424.411us       8.00 MB           0 B             2                                    [[256, 4096]]            --  
       aten::clamp_min         2.09%     841.296us         2.09%     841.296us     420.648us       8.00 MB       8.00 MB             2                                [[256, 4096], []]            --  
----------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  -----------------------------------------------  ------------  
Self CPU time total: 40.175ms

USDT:<timestamp> <pid>:<tid> SyncActivityProfilerHandler.cpp:39] profiler_start
[W <timestamp> CPUAllocator.cpp:244] Memory block of unknown size was allocated before the profiling started, profiler results will not include the deallocation event
USDT:<timestamp> <pid>:<tid> SyncActivityProfilerHandler.cpp:48] profiler_stop
=== Training cycle done (step 5) ===
-------------------------------------------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
                                                   Name    Self CPU %      Self CPU   CPU total %     CPU total  CPU time avg       CPU Mem  Self CPU Mem    # of Calls  
-------------------------------------------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
                                               aten::mm        48.90%     117.944ms        48.91%     117.949ms       7.863ms     252.47 MB     252.47 MB            15  
                                            aten::addmm        28.18%      67.973ms        28.70%      69.217ms       7.691ms      12.01 MB      12.01 MB             9  
                                             aten::add_        16.78%      40.464ms        16.78%      40.464ms       2.248ms           0 B           0 B            18  
                      Optimizer.zero_grad#SGD.zero_grad         2.34%       5.647ms         2.34%       5.648ms       1.883ms    -160.38 MB    -160.38 MB             3  
                               aten::threshold_backward         0.85%       2.060ms         0.85%       2.060ms     343.344us      12.00 MB      12.00 MB             6  
                                              aten::sum         0.65%       1.573ms         0.67%       1.606ms     178.494us      96.12 KB      96.12 KB             9  
                                          aten::normal_         0.53%       1.286ms         0.53%       1.286ms     428.678us           0 B           0 B             3  
                                            aten::copy_         0.51%       1.218ms         0.51%       1.218ms     135.343us           0 B           0 B             9  
                                        aten::clamp_min         0.38%     912.411us         0.38%     912.411us     152.069us      12.00 MB      12.00 MB             6  
                                                forward         0.10%     231.363us        29.63%      71.460ms      23.820ms      12.01 MB     -15.01 KB             3  
-------------------------------------------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
Self CPU time total: 241.177ms

.../site-packages/torch/profiler/profiler.py:494: UserWarning: Warning: Profiler clears events at the end of each cycle. Only events from the current cycle will be reported. To keep events across cycles, set acc_events=True.
  _warn_once(
USDT:<timestamp> <pid>:<tid> SyncActivityProfilerHandler.cpp:39] profiler_start
USDT:<timestamp> <pid>:<tid> SyncActivityProfilerHandler.cpp:48] profiler_stop
=== Training cycle done (step 10) ===
-------------------------------------------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
                                                   Name    Self CPU %      Self CPU   CPU total %     CPU total  CPU time avg       CPU Mem  Self CPU Mem    # of Calls  
-------------------------------------------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
                                               aten::mm        40.19%     116.878ms        40.19%     116.887ms       7.792ms     252.47 MB     252.47 MB            15  
                                            aten::addmm        35.51%     103.268ms        35.96%     104.569ms      11.619ms      12.01 MB      12.01 MB             9  
                                             aten::add_        15.16%      44.076ms        15.16%      44.076ms       2.449ms           0 B           0 B            18  
                      Optimizer.zero_grad#SGD.zero_grad         2.68%       7.797ms         2.68%       7.797ms       2.599ms    -224.39 MB    -224.39 MB             3  
                                        aten::clamp_min         2.39%       6.963ms         2.39%       6.963ms       1.160ms      12.00 MB      12.00 MB             6  
                               aten::threshold_backward         0.86%       2.496ms         0.86%       2.496ms     416.001us      12.00 MB      12.00 MB             6  
                                          aten::normal_         0.62%       1.802ms         0.62%       1.802ms     600.762us           0 B           0 B             3  
                                              aten::sum         0.56%       1.620ms         0.57%       1.667ms     185.168us      96.12 KB      96.12 KB             9  
                                          ProfilerStep*         0.54%       1.557ms       101.31%     294.624ms      98.208ms      16.67 MB      -1.00 MB             3  
                                            aten::copy_         0.44%       1.268ms         0.44%       1.268ms     140.900us           0 B           0 B             9  
-------------------------------------------------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  ------------  
Self CPU time total: 290.814ms
```
