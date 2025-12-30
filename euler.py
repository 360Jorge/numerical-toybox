def euler(f, x0, y0, h, steps):
    """
    f: function f(x, y) for dy/dx = f(x, y)
    x0, y0: initial condition
    h: step size
    steps: number of iterations
    """
    xs = [x0]
    ys = [y0]

    for _ in range(steps):
        y0 = y0 + h * f(x0, y0)
        x0 = x0 + h
        xs.append(x0)
        ys.append(y0)

    return xs, ys


# quick test
if __name__ == "__main__":
    def f(x, y): return y
    xs, ys = euler(f, 0, 1, 0.1, 10)
    print(xs)
    print(ys)
