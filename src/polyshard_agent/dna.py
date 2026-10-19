"""AI-DNA = reproducible content-addressed model/seed manifest, NOT magical decompression."""
from dataclasses import dataclass, asdict
from shdccp_core.envelope import digest_hex

@dataclass(frozen=True)
class AIDNASeed:
    seed_kind:str      # procedural | quantized | pointer | dictionary
    codec_id:str
    model_digest:str
    seed_digest:str
    decoder_digest:str
    residual_digest:str | None
    reconstruction_error_budget:float
    context_schema:str
    def __post_init__(self):
        if self.seed_kind not in ('procedural','quantized','pointer','dictionary'):
            raise ValueError('explicit AI-DNA seed_kind required')
        if self.reconstruction_error_budget<0: raise ValueError('nonnegative error budget required')
    @property
    def manifest_digest(self): return digest_hex(asdict(self))

class AIDNALedger:
    """Local Merkle-like hash-linked append-only manifest history (not blockchain consensus)."""
    def __init__(self): self.blocks=[]
    def append(self,seed:AIDNASeed, approved_by:str):
        prior=self.blocks[-1]['hash'] if self.blocks else 'GENESIS'
        block={'prior':prior,'manifest_hash':seed.manifest_digest,'approved_by':approved_by}
        block['hash']=digest_hex(block)
        self.blocks.append(block)
        return block
    def verify(self):
        prev='GENESIS'
        for block in self.blocks:
            if block.get('prior') != prev: return False
            payload={k:v for k,v in block.items() if k!='hash'}
            if digest_hex(payload)!=block.get('hash'): return False
            prev=block['hash']
        return True
