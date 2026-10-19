"""Locally sovereign agent; transmits authorized projections instead of its RAG corpus."""
from dataclasses import asdict
import struct
from shdccp_core.tile import pack
from shdccp_core.envelope import digest_hex, sign_dev_hmac
from .clock import stamp
from .rag import LocalRAG
from .dna import AIDNALedger

class PolyShardAgent:
    def __init__(self, agent_id:str, dev_key:bytes, *, reference_epoch_ns=None, clock_uncertainty_ns=1_000_000):
        self.agent_id=agent_id
        self._key=dev_key
        self.seq=0
        self.rag=LocalRAG()
        self.dna=AIDNALedger()
        self.reference_epoch_ns=reference_epoch_ns
        self.clock_uncertainty_ns=clock_uncertainty_ns

    def observe(self, *, scene_id, point, frame_id='world', view='visual',
                confidence=0.8, claim='observation', purpose='scene_alignment',
                consent_scopes=None, evidence_hash=None):
        if len(point)!=3 or any(not isinstance(x,int) for x in point):
            raise ValueError('point must be a 3-vector of exact integer lattice coordinates')
        if not (0<=confidence<=1): raise ValueError('confidence outside [0,1]')
        tick=stamp(self.reference_epoch_ns, uncertainty_ns=self.clock_uncertainty_ns)
        self.seq+=1
        core=int.from_bytes(struct.pack('>f',float(confidence)),'big')
        tile=pack(core=core,scale=0,stream_slot=self.seq%12,form_id=3,
                  step_index=0,gate=0,structure=0,wheel_unit=0,cycle_step=tick.cycle_step)
        data={
            'schema_version':'1.0.0','protocol_id':'SHDCCP-EINSTEIN-1',
            'agent_id':self.agent_id,'seq':self.seq,
            'scene_id':scene_id,'view':view,'claim':claim,'purpose':purpose,
            'tile_hex':tile.hex(), 'frame_id':frame_id, 'point':list(point),
            'time':{'epoch_ns':tick.epoch_ns,'uncertainty_ns':tick.uncertainty_ns,
                    'clock_authority':tick.authority,'tick_index':tick.tick_index,
                    'cycle_step':tick.cycle_step,'phase_3':tick.phase_3},
            'consent_scopes':list(consent_scopes or ('spatial_share',)),
            'evidence_hash':evidence_hash or digest_hex({'agent_id':self.agent_id,'claim':claim,'point':point,'view':view,'scene_id':scene_id}),
        }
        data['event_id']=digest_hex(data)
        data['dev_mac']=sign_dev_hmac(data,self._key)
        return data
