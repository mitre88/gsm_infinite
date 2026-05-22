def calculate_auc(x, y, min_op=2, stop_below=0.05):
    """Calculate leaderboard-style AUC as a left Riemann sum.

    The paper describes AUC from op=2, truncated once accuracy drops below 5%.
    The result is scaled by 100 to match the dashboard display.
    """
    points = sorted(
        (float(op), float(acc)) for op, acc in zip(x, y) if float(op) >= min_op
    )
    if len(points) < 2:
        return 0

    auc = 0
    for (left_op, left_acc), (right_op, _) in zip(points, points[1:]):
        if left_acc < stop_below:
            break
        auc += left_acc * (right_op - left_op)

    return auc * 100
