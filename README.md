# biochain-polyshard-agent

Local-autonomous PolyShard Agent: one-agent SQLite RAG, AI DNA seeds, geometric clock tags, policy-scoped observations, canonical Tile egress and localhost federation client. LLM provider adapters and real cryptographic identities are future work.

Integration: contracts are defined by the shared `biochain-shdccp-core` releases. This repository is designed to be split and versioned independently; currently all six roots share a developer umbrella workspace.

Tiles follow `SHDCCP-EINSTEIN-2`, layout 1 of the [twelve default kernel layouts](https://github.com/BioChainAI/SHD-CCP/blob/main/SHD-CCP_Kernel_Ontology/00_Ontology_Core/default_layouts.md), from `biochain-shdccp-core` 0.2: the Form ID sits at bits 60–63, by [SHD-CCP decision D1](https://github.com/BioChainAI/SHD-CCP/tree/main/decisions/D1-form-id-position). Every event names that layout in `protocol_id`.

Reference command from workspace root: `python ../../run_demo.py`
