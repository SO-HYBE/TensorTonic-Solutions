import torch

def isoflop_optimal_frontier(compute_budgets: torch.Tensor, parameter_counts: torch.Tensor, terminal_losses: torch.Tensor) -> dict:
    """
    Returns a dict: optima (list of dicts), frontier_scale, frontier_exponent.
    """
    optima = []
    log_Ns = []
    for i, row in enumerate(parameter_counts):
        x = torch.log(row)
        C = compute_budgets[i]
        least_sq = torch.linalg.lstsq(torch.stack([x**2, x, torch.ones_like(x)],dim=1),terminal_losses[i])
        ac,bc,cc = least_sq.solution
        x_star = - bc / (2 * ac)
        log_Ns.append(x_star)
        Nc = torch.exp(x_star)
        Dc = C / (6 * Nc)
        Lc = ac * (x_star**2) + (bc * x_star) + cc
    
        optima.append({"compute":float(compute_budgets[i]),"parameters":float(Nc),"tokens":float(Dc),"loss":float(Lc)})

    A = torch.stack([torch.log(compute_budgets), torch.ones_like(compute_budgets)], dim=1)
    alpha , log_k = torch.linalg.lstsq(A, torch.stack(log_Ns)).solution
    k = torch.exp(log_k)
    return {"optima":optima, "frontier_scale": float(k), "frontier_exponent": float(alpha)}