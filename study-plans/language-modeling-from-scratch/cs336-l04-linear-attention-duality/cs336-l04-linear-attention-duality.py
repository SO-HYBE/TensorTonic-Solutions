import torch

def linear_attention_duality(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> dict:
    """
    Returns a dict of tensors: parallel_output, recurrent_output, final_state.
    """
    orig_dtype = q.dtype
    q = q.to(torch.float32)
    k = k.to(torch.float32)
    v = v.to(torch.float32)
    S = torch.zeros((q.shape[0], q.shape[-1], v.shape[-1]), dtype = torch.float32, device = q.device)
    y = torch.zeros((q.shape[0], q.shape[1], v.shape[-1]), dtype = torch.float32, device = q.device)
    for t in range(q.shape[1]):
        S = S + torch.bmm(k[:, t].unsqueeze(2), v[:, t].unsqueeze(1))
        y[:, t] = torch.bmm(q[:, t].unsqueeze(1), S).squeeze(1)
    scores = q @ k.transpose(-2, -1)
    Y = (scores * torch.tril(torch.ones(q.shape[1], q.shape[1], device=q.device))) @ v
    return {"parallel_output": Y.to(orig_dtype), "recurrent_output": y.to(orig_dtype), "final_state": S.to(orig_dtype)}