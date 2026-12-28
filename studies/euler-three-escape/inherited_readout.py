"""Causal upper-feature tests for prediction error after a lower-weight release."""
import numpy as np


class EndpointHistory:
    """Signed partition of a terminal three-prediction change on two coupled paths."""
    def __init__(self, h, release, cuts):
        self.h = h
        self.start = round(release/h)
        self.cuts = [self.start]+[round(t/h) for t in cuts if t>release]
        self.history = []

    def append(self, baseline, perturbed, readout, residual):
        self.history.append((perturbed, perturbed-baseline, readout.copy(), residual))

    def decompose(self, k):
        eta = 2*self.h/3
        V, diff, w, residual = self.history[-1]
        rows = len(V)
        q = V.copy()
        direct = diff.T @ w/rows
        cuts = [j for j in self.cuts if j < k]+[k]
        terms = [np.zeros(3) for _ in cuts[:-1]]
        # Propagate three terminal tests through the actual perturbed readout.
        for j in range(k-1,self.start-1,-1):
            V, diff, w, residual = self.history[j-self.start]
            measured = V.T @ q/rows
            local = eta*((q.T @ diff/rows) @ residual-measured.T @ (diff.T @ w/rows))
            terms[np.searchsorted(cuts,j,side='right')-1] += local
            q -= eta*(V @ measured)
        total = direct + sum(terms)
        records = []
        def record(name,left,right,vec):
            records.append(dict(t=k*self.h,kind=name,left=left*self.h,right=right*self.h,
                                df1=vec[0],df2=vec[1],df3=vec[2],norm=np.linalg.norm(vec)))
        for i,term in enumerate(terms):
            record('interval',cuts[i],cuts[i+1],term)
        record('endpoint',k,k,direct)
        record('sum',self.start,k,total)
        return total, records


class ReadoutTest:
    def __init__(self, common_readout, eta, anchors):
        self.eta = eta
        self.anchors = set(anchors)
        self.bank = np.empty((len(common_readout), 0))
        self.trial = common_readout.copy()
        self.correction = np.zeros_like(common_readout)
        self.discarded = np.zeros_like(common_readout)
        self.energy = 0.
        self.no_feedback_energy = 0.
        self.absolute_energy = 0.
        self.blocks = []

    def update(self, k, features, baseline_prediction, baseline_residual, actual_gap):
        rows = len(features)
        if k in self.anchors:
            rem = features - self.bank @ (self.bank.T @ features)
            rem -= self.bank @ (self.bank.T @ rem)
            u, sigma, _ = np.linalg.svd(rem, full_matrices=False)
            extra = u[:, sigma > 1e-9*np.sqrt(rows)]
            self.bank = np.column_stack((self.bank, extra))
            self.blocks.append([self.bank, 0.])
        def rms_op(x):
            return np.sqrt(max(0.,np.linalg.eigvalsh(x.T @ x/rows)[-1]))
        span = self.bank @ (self.bank.T @ features)
        perp = features - span
        initial_drive = self.trial @ features/rows - baseline_prediction
        approx = initial_drive + self.correction @ features/rows
        # The remaining forcing is -V_k^* eta sum_{j<k}(I-P_j)V_j approx_j.
        drive = -(self.discarded @ features)/rows
        drive_bound = 0.
        for bank, weight in self.blocks:
            drive_bound += rms_op(features-bank @ (bank.T @ features))*weight
        q = rms_op(features)
        # sup ||V_j||^2 <= 3 for tanh. Complete the square in the storage identity.
        endpoint = q/np.sqrt(2*(1-1.5*self.eta))
        remainder = np.linalg.norm(drive) + endpoint*np.sqrt(self.energy)
        absolute = drive_bound+endpoint*np.sqrt(self.absolute_energy)
        without = np.linalg.norm(initial_drive)+endpoint*np.sqrt(self.no_feedback_energy)
        err = np.linalg.norm(actual_gap-approx)
        if (err>remainder+1e-10 or np.linalg.norm(drive)>drive_bound+1e-10
                or np.linalg.norm(actual_gap)>without+1e-10):
            raise ArithmeticError('readout error bound failed')
        values = dict(no_feedback_bound=without, drive=np.linalg.norm(initial_drive),
                      estimated=np.linalg.norm(approx), estimate_error=err,
                      remainder_bound=remainder, absolute_remainder=absolute)
        self.energy += self.eta*(drive @ drive)
        self.no_feedback_energy += self.eta*(initial_drive @ initial_drive)
        self.absolute_energy += self.eta*drive_bound**2
        self.trial += self.eta*(features @ baseline_residual)
        self.correction -= self.eta*(span @ approx)
        self.discarded += self.eta*(perp @ approx)
        self.blocks[-1][1] += self.eta*rms_op(perp)*np.linalg.norm(approx)
        return values
