# Micrograd

12 December 2026

I decided to brush up on core ML concepts with Andrej Karpathy's [micrograd](https://github.com/karpathy/micrograd) (and the accompanying [video lecture](https://www.youtube.com/watch?v=VMj-3S1tku0)) before going too much further with compute verification topics; I'd like to be able to understand a finer grain of detail than just "capabilities" where useful. It's clear to me that the scope of frontier models' architecture and implementation greatly exceeds what's shown here but if Karpathy is to be believed, it's "just efficiency" that comprises the difference and autograd/backprop still hold.

## What's involved

- **Value**: a wrapper around a numeric value, math operations (arithmetic and corresponding chain rule operations), pointers to input values, and partial derivative value (gradient)
- **Neuron**: a list of values/weights with a bias and computes `activation(w*x + b)` on its inputs
- **Layer**: an ordered collection of neurons
- **Model**: a callable and ordered collection of layers
- **Loss**: a function that computes the error between outputs of a model (forward pass) against expected outputs
- **Backpropagation**: calling `backward()` on the model, which computes gradients - partial derivative values to implement gradient descent 
- **Gradient Descent**: Updating each parameter according to its gradient, then zeroing them out

## How it works

The values, neurons, layers, and model above allow building a DAG of expressions that implements a "forward pass" computation, as well as computing partial derivative values (via chain rule) of the loss with respect to each value to support a "backward pass". A loss function is called on the model outputs to measure the performance/accuracy, and backpropagation computes gradients of the loss to support updating the neurons/weights (given the partial derivative values) in the backward pass to improve performance on future computations.

## Details

The values themselves hold the substance of the functionality which enables this - most notably the pointers to preceding nodes and the definition of each operation which allow the forward/backward pass to actually work. Each math op (`__add__`, `__mul__`, `__pow__`, etc.) implements the expected math but also has a `_backward` closure, which uses `out.grad` by the local derivative with respect to each input and accumulates into that input's `.grad`. This is then used to update weights in gradient descent.

## References

- Karpathy, A. (2020). *micrograd* [Computer software]. GitHub. https://github.com/karpathy/micrograd
- Karpathy, A. (2022, August 16). *The spelled-out intro to neural networks and backpropagation: building micrograd* [Video]. YouTube. https://www.youtube.com/watch?v=VMj-3S1tku0
