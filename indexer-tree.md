.
├── bin
│   └── index
├── code_parser.py
├── config.py
├── docker-compose.yml
├── indexer.py
├── __init__.py
├── install.sh
├── __pycache__
│   ├── code_parser.cpython-312.pyc
│   ├── code_parser.cpython-314.pyc
│   ├── config.cpython-312.pyc
│   ├── config.cpython-314.pyc
│   ├── indexer.cpython-312.pyc
│   ├── qdrant_manager.cpython-312.pyc
│   ├── qdrant_manager.cpython-314.pyc
│   ├── voyage_client.cpython-312.pyc
│   └── voyage_client.cpython-314.pyc
├── qdrant_manager.py
├── qdrant_storage
│   ├── aliases
│   │   └── data.json
│   ├── collections
│   │   ├── code_index
│   │   │   ├── 0
│   │   │   │   ├── newest_clocks.json
│   │   │   │   ├── replica_state.json
│   │   │   │   ├── segments
│   │   │   │   │   ├── 033576a1-d2f4-4b50-9891-ff4a3f8d24cb
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 60c8e164-e0f3-41e8-a72d-6e6caa2d9c10
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 60cb8f53-34c8-4cbd-9de7-69e1289c844c
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 60f05e5c-b94e-4306-81e9-da39bd22fa61
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 91e53ed3-6afe-45ca-8d4b-d477738c147d
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 98e19793-b0c2-4e67-b5b7-0f2eb6682466
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── c2dd3313-725f-491a-9d21-3292ae8639dc
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   └── f140c0d4-111b-413b-925a-7cf92b752760
│   │   │   │   │       ├── mutable_id_tracker.mappings
│   │   │   │   │       ├── mutable_id_tracker.versions
│   │   │   │   │       ├── payload_index
│   │   │   │   │       │   └── config.json
│   │   │   │   │       ├── payload_storage
│   │   │   │   │       │   ├── bitmask.dat
│   │   │   │   │       │   ├── config.json
│   │   │   │   │       │   ├── gaps.dat
│   │   │   │   │       │   ├── page_0.dat
│   │   │   │   │       │   └── tracker.dat
│   │   │   │   │       ├── segment.json
│   │   │   │   │       ├── vector_storage
│   │   │   │   │       │   ├── deleted
│   │   │   │   │       │   │   ├── flags_a.dat
│   │   │   │   │       │   │   └── status.dat
│   │   │   │   │       │   └── vectors
│   │   │   │   │       │       ├── chunk_0.mmap
│   │   │   │   │       │       ├── config.json
│   │   │   │   │       │       └── status.dat
│   │   │   │   │       └── version.info
│   │   │   │   ├── shard_config.json
│   │   │   │   └── wal
│   │   │   │       ├── first-index
│   │   │   │       ├── open-1
│   │   │   │       └── open-2
│   │   │   ├── config.json
│   │   │   ├── shard_key_mapping.json
│   │   │   └── version.info
│   │   ├── floe
│   │   │   ├── 0
│   │   │   │   ├── newest_clocks.json
│   │   │   │   ├── replica_state.json
│   │   │   │   ├── segments
│   │   │   │   │   ├── 5d634d94-66fb-40cf-aa23-1aa365b083d5
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 61029009-d0f2-4368-a785-fcca00583482
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 66641a0c-1c3a-40ce-8a07-3f5ca46288bf
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 6cc0f5ef-831c-4a1c-85e7-9827a0f3c8ac
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── 73081706-793c-4c82-a35e-c193a1492102
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── b98d1cc4-c729-4ebb-97d4-2f1ba5246f17
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   ├── ebaddc93-edcd-4d2a-b50e-5b40d92db8d2
│   │   │   │   │   │   ├── mutable_id_tracker.mappings
│   │   │   │   │   │   ├── mutable_id_tracker.versions
│   │   │   │   │   │   ├── payload_index
│   │   │   │   │   │   │   └── config.json
│   │   │   │   │   │   ├── payload_storage
│   │   │   │   │   │   │   ├── bitmask.dat
│   │   │   │   │   │   │   ├── config.json
│   │   │   │   │   │   │   ├── gaps.dat
│   │   │   │   │   │   │   ├── page_0.dat
│   │   │   │   │   │   │   └── tracker.dat
│   │   │   │   │   │   ├── segment.json
│   │   │   │   │   │   ├── vector_storage
│   │   │   │   │   │   │   ├── deleted
│   │   │   │   │   │   │   │   ├── flags_a.dat
│   │   │   │   │   │   │   │   └── status.dat
│   │   │   │   │   │   │   └── vectors
│   │   │   │   │   │   │       ├── chunk_0.mmap
│   │   │   │   │   │   │       ├── config.json
│   │   │   │   │   │   │       └── status.dat
│   │   │   │   │   │   └── version.info
│   │   │   │   │   └── f29d5174-f3d5-4326-8660-7f51ccba0c26
│   │   │   │   │       ├── mutable_id_tracker.mappings
│   │   │   │   │       ├── mutable_id_tracker.versions
│   │   │   │   │       ├── payload_index
│   │   │   │   │       │   └── config.json
│   │   │   │   │       ├── payload_storage
│   │   │   │   │       │   ├── bitmask.dat
│   │   │   │   │       │   ├── config.json
│   │   │   │   │       │   ├── gaps.dat
│   │   │   │   │       │   ├── page_0.dat
│   │   │   │   │       │   └── tracker.dat
│   │   │   │   │       ├── segment.json
│   │   │   │   │       ├── vector_storage
│   │   │   │   │       │   ├── deleted
│   │   │   │   │       │   │   ├── flags_a.dat
│   │   │   │   │       │   │   └── status.dat
│   │   │   │   │       │   └── vectors
│   │   │   │   │       │       ├── chunk_0.mmap
│   │   │   │   │       │       ├── config.json
│   │   │   │   │       │       └── status.dat
│   │   │   │   │       └── version.info
│   │   │   │   ├── shard_config.json
│   │   │   │   └── wal
│   │   │   │       ├── first-index
│   │   │   │       ├── open-1
│   │   │   │       └── open-2
│   │   │   ├── config.json
│   │   │   ├── shard_key_mapping.json
│   │   │   └── version.info
│   │   └── floe-labs
│   │       ├── 0
│   │       │   ├── newest_clocks.json
│   │       │   ├── replica_state.json
│   │       │   ├── segments
│   │       │   │   ├── 2a618358-2695-4393-b1d2-154f90fdef0d
│   │       │   │   │   ├── mutable_id_tracker.mappings
│   │       │   │   │   ├── mutable_id_tracker.versions
│   │       │   │   │   ├── payload_index
│   │       │   │   │   │   └── config.json
│   │       │   │   │   ├── payload_storage
│   │       │   │   │   │   ├── bitmask.dat
│   │       │   │   │   │   ├── config.json
│   │       │   │   │   │   ├── gaps.dat
│   │       │   │   │   │   ├── page_0.dat
│   │       │   │   │   │   └── tracker.dat
│   │       │   │   │   ├── segment.json
│   │       │   │   │   ├── vector_storage
│   │       │   │   │   │   ├── deleted
│   │       │   │   │   │   │   ├── flags_a.dat
│   │       │   │   │   │   │   └── status.dat
│   │       │   │   │   │   └── vectors
│   │       │   │   │   │       ├── chunk_0.mmap
│   │       │   │   │   │       ├── config.json
│   │       │   │   │   │       └── status.dat
│   │       │   │   │   └── version.info
│   │       │   │   ├── 31f82364-1a87-4fea-9ec7-06b2a722ceca
│   │       │   │   │   ├── mutable_id_tracker.mappings
│   │       │   │   │   ├── mutable_id_tracker.versions
│   │       │   │   │   ├── payload_index
│   │       │   │   │   │   └── config.json
│   │       │   │   │   ├── payload_storage
│   │       │   │   │   │   ├── bitmask.dat
│   │       │   │   │   │   ├── config.json
│   │       │   │   │   │   ├── gaps.dat
│   │       │   │   │   │   ├── page_0.dat
│   │       │   │   │   │   └── tracker.dat
│   │       │   │   │   ├── segment.json
│   │       │   │   │   ├── vector_storage
│   │       │   │   │   │   ├── deleted
│   │       │   │   │   │   │   ├── flags_a.dat
│   │       │   │   │   │   │   └── status.dat
│   │       │   │   │   │   └── vectors
│   │       │   │   │   │       ├── chunk_0.mmap
│   │       │   │   │   │       ├── config.json
│   │       │   │   │   │       └── status.dat
│   │       │   │   │   └── version.info
│   │       │   │   ├── 8651e148-4a3b-4468-9071-38da79aa9b69
│   │       │   │   │   ├── mutable_id_tracker.mappings
│   │       │   │   │   ├── mutable_id_tracker.versions
│   │       │   │   │   ├── payload_index
│   │       │   │   │   │   └── config.json
│   │       │   │   │   ├── payload_storage
│   │       │   │   │   │   ├── bitmask.dat
│   │       │   │   │   │   ├── config.json
│   │       │   │   │   │   ├── gaps.dat
│   │       │   │   │   │   ├── page_0.dat
│   │       │   │   │   │   └── tracker.dat
│   │       │   │   │   ├── segment.json
│   │       │   │   │   ├── vector_storage
│   │       │   │   │   │   ├── deleted
│   │       │   │   │   │   │   ├── flags_a.dat
│   │       │   │   │   │   │   └── status.dat
│   │       │   │   │   │   └── vectors
│   │       │   │   │   │       ├── chunk_0.mmap
│   │       │   │   │   │       ├── config.json
│   │       │   │   │   │       └── status.dat
│   │       │   │   │   └── version.info
│   │       │   │   ├── 8de9b814-8032-4409-8392-b36f8a8e9012
│   │       │   │   │   ├── mutable_id_tracker.mappings
│   │       │   │   │   ├── mutable_id_tracker.versions
│   │       │   │   │   ├── payload_index
│   │       │   │   │   │   └── config.json
│   │       │   │   │   ├── payload_storage
│   │       │   │   │   │   ├── bitmask.dat
│   │       │   │   │   │   ├── config.json
│   │       │   │   │   │   ├── gaps.dat
│   │       │   │   │   │   ├── page_0.dat
│   │       │   │   │   │   └── tracker.dat
│   │       │   │   │   ├── segment.json
│   │       │   │   │   ├── vector_storage
│   │       │   │   │   │   ├── deleted
│   │       │   │   │   │   │   ├── flags_a.dat
│   │       │   │   │   │   │   └── status.dat
│   │       │   │   │   │   └── vectors
│   │       │   │   │   │       ├── chunk_0.mmap
│   │       │   │   │   │       ├── config.json
│   │       │   │   │   │       └── status.dat
│   │       │   │   │   └── version.info
│   │       │   │   ├── 927cfba9-39cf-4864-8256-93b49388ba90
│   │       │   │   │   ├── mutable_id_tracker.mappings
│   │       │   │   │   ├── mutable_id_tracker.versions
│   │       │   │   │   ├── payload_index
│   │       │   │   │   │   └── config.json
│   │       │   │   │   ├── payload_storage
│   │       │   │   │   │   ├── bitmask.dat
│   │       │   │   │   │   ├── config.json
│   │       │   │   │   │   ├── gaps.dat
│   │       │   │   │   │   ├── page_0.dat
│   │       │   │   │   │   └── tracker.dat
│   │       │   │   │   ├── segment.json
│   │       │   │   │   ├── vector_storage
│   │       │   │   │   │   ├── deleted
│   │       │   │   │   │   │   ├── flags_a.dat
│   │       │   │   │   │   │   └── status.dat
│   │       │   │   │   │   └── vectors
│   │       │   │   │   │       ├── chunk_0.mmap
│   │       │   │   │   │       ├── config.json
│   │       │   │   │   │       └── status.dat
│   │       │   │   │   └── version.info
│   │       │   │   ├── 947652a0-4ca8-40f8-8b32-092f9d8c86dc
│   │       │   │   │   ├── mutable_id_tracker.mappings
│   │       │   │   │   ├── mutable_id_tracker.versions
│   │       │   │   │   ├── payload_index
│   │       │   │   │   │   └── config.json
│   │       │   │   │   ├── payload_storage
│   │       │   │   │   │   ├── bitmask.dat
│   │       │   │   │   │   ├── config.json
│   │       │   │   │   │   ├── gaps.dat
│   │       │   │   │   │   ├── page_0.dat
│   │       │   │   │   │   └── tracker.dat
│   │       │   │   │   ├── segment.json
│   │       │   │   │   ├── vector_storage
│   │       │   │   │   │   ├── deleted
│   │       │   │   │   │   │   ├── flags_a.dat
│   │       │   │   │   │   │   └── status.dat
│   │       │   │   │   │   └── vectors
│   │       │   │   │   │       ├── chunk_0.mmap
│   │       │   │   │   │       ├── config.json
│   │       │   │   │   │       └── status.dat
│   │       │   │   │   └── version.info
│   │       │   │   ├── aa909714-fe16-414e-9f9b-036ef8c69f23
│   │       │   │   │   ├── mutable_id_tracker.mappings
│   │       │   │   │   ├── mutable_id_tracker.versions
│   │       │   │   │   ├── payload_index
│   │       │   │   │   │   └── config.json
│   │       │   │   │   ├── payload_storage
│   │       │   │   │   │   ├── bitmask.dat
│   │       │   │   │   │   ├── config.json
│   │       │   │   │   │   ├── gaps.dat
│   │       │   │   │   │   ├── page_0.dat
│   │       │   │   │   │   └── tracker.dat
│   │       │   │   │   ├── segment.json
│   │       │   │   │   ├── vector_storage
│   │       │   │   │   │   ├── deleted
│   │       │   │   │   │   │   ├── flags_a.dat
│   │       │   │   │   │   │   └── status.dat
│   │       │   │   │   │   └── vectors
│   │       │   │   │   │       ├── chunk_0.mmap
│   │       │   │   │   │       ├── config.json
│   │       │   │   │   │       └── status.dat
│   │       │   │   │   └── version.info
│   │       │   │   └── bb38ed8b-c4f0-47a2-8af8-22b7708a2ca9
│   │       │   │       ├── mutable_id_tracker.mappings
│   │       │   │       ├── mutable_id_tracker.versions
│   │       │   │       ├── payload_index
│   │       │   │       │   └── config.json
│   │       │   │       ├── payload_storage
│   │       │   │       │   ├── bitmask.dat
│   │       │   │       │   ├── config.json
│   │       │   │       │   ├── gaps.dat
│   │       │   │       │   ├── page_0.dat
│   │       │   │       │   └── tracker.dat
│   │       │   │       ├── segment.json
│   │       │   │       ├── vector_storage
│   │       │   │       │   ├── deleted
│   │       │   │       │   │   ├── flags_a.dat
│   │       │   │       │   │   └── status.dat
│   │       │   │       │   └── vectors
│   │       │   │       │       ├── chunk_0.mmap
│   │       │   │       │       ├── config.json
│   │       │   │       │       └── status.dat
│   │       │   │       └── version.info
│   │       │   ├── shard_config.json
│   │       │   └── wal
│   │       │       ├── first-index
│   │       │       ├── open-1
│   │       │       └── open-2
│   │       ├── config.json
│   │       ├── shard_key_mapping.json
│   │       └── version.info
│   └── raft_state.json
├── README.md
├── requirements.txt
├── venv
│   ├── bin
│   │   ├── activate
│   │   ├── activate.csh
│   │   ├── activate.fish
│   │   ├── Activate.ps1
│   │   ├── f2py
│   │   ├── httpx
│   │   ├── normalizer
│   │   ├── numpy-config
│   │   ├── pip
│   │   ├── pip3
│   │   ├── pip3.14
│   │   ├── python -> python3.14
│   │   ├── python3 -> python3.14
│   │   ├── python3.14 -> /home/linuxbrew/.linuxbrew/opt/python@3.14/bin/python3.14
│   │   └── 𝜋thon -> python3.14
│   ├── .gitignore
│   ├── include
│   ├── lib
│   │   └── python3.14
│   │       └── site-packages
│   │           ├── annotated_types
│   │           │   ├── __init__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   └── test_cases.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   └── test_cases.py
│   │           ├── annotated_types-0.7.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── anyio
│   │           │   ├── abc
│   │           │   │   ├── _eventloop.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _eventloop.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _resources.cpython-314.pyc
│   │           │   │   │   ├── _sockets.cpython-314.pyc
│   │           │   │   │   ├── _streams.cpython-314.pyc
│   │           │   │   │   ├── _subprocesses.cpython-314.pyc
│   │           │   │   │   ├── _tasks.cpython-314.pyc
│   │           │   │   │   └── _testing.cpython-314.pyc
│   │           │   │   ├── _resources.py
│   │           │   │   ├── _sockets.py
│   │           │   │   ├── _streams.py
│   │           │   │   ├── _subprocesses.py
│   │           │   │   ├── _tasks.py
│   │           │   │   └── _testing.py
│   │           │   ├── _backends
│   │           │   │   ├── _asyncio.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _asyncio.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── _trio.cpython-314.pyc
│   │           │   │   └── _trio.py
│   │           │   ├── _core
│   │           │   │   ├── _asyncio_selector_thread.py
│   │           │   │   ├── _contextmanagers.py
│   │           │   │   ├── _eventloop.py
│   │           │   │   ├── _exceptions.py
│   │           │   │   ├── _fileio.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _asyncio_selector_thread.cpython-314.pyc
│   │           │   │   │   ├── _contextmanagers.cpython-314.pyc
│   │           │   │   │   ├── _eventloop.cpython-314.pyc
│   │           │   │   │   ├── _exceptions.cpython-314.pyc
│   │           │   │   │   ├── _fileio.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _resources.cpython-314.pyc
│   │           │   │   │   ├── _signals.cpython-314.pyc
│   │           │   │   │   ├── _sockets.cpython-314.pyc
│   │           │   │   │   ├── _streams.cpython-314.pyc
│   │           │   │   │   ├── _subprocesses.cpython-314.pyc
│   │           │   │   │   ├── _synchronization.cpython-314.pyc
│   │           │   │   │   ├── _tasks.cpython-314.pyc
│   │           │   │   │   ├── _tempfile.cpython-314.pyc
│   │           │   │   │   ├── _testing.cpython-314.pyc
│   │           │   │   │   └── _typedattr.cpython-314.pyc
│   │           │   │   ├── _resources.py
│   │           │   │   ├── _signals.py
│   │           │   │   ├── _sockets.py
│   │           │   │   ├── _streams.py
│   │           │   │   ├── _subprocesses.py
│   │           │   │   ├── _synchronization.py
│   │           │   │   ├── _tasks.py
│   │           │   │   ├── _tempfile.py
│   │           │   │   ├── _testing.py
│   │           │   │   └── _typedattr.py
│   │           │   ├── from_thread.py
│   │           │   ├── functools.py
│   │           │   ├── __init__.py
│   │           │   ├── lowlevel.py
│   │           │   ├── __pycache__
│   │           │   │   ├── from_thread.cpython-314.pyc
│   │           │   │   ├── functools.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── lowlevel.cpython-314.pyc
│   │           │   │   ├── pytest_plugin.cpython-314.pyc
│   │           │   │   ├── to_interpreter.cpython-314.pyc
│   │           │   │   ├── to_process.cpython-314.pyc
│   │           │   │   └── to_thread.cpython-314.pyc
│   │           │   ├── pytest_plugin.py
│   │           │   ├── py.typed
│   │           │   ├── streams
│   │           │   │   ├── buffered.py
│   │           │   │   ├── file.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── memory.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── buffered.cpython-314.pyc
│   │           │   │   │   ├── file.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── memory.cpython-314.pyc
│   │           │   │   │   ├── stapled.cpython-314.pyc
│   │           │   │   │   ├── text.cpython-314.pyc
│   │           │   │   │   └── tls.cpython-314.pyc
│   │           │   │   ├── stapled.py
│   │           │   │   ├── text.py
│   │           │   │   └── tls.py
│   │           │   ├── to_interpreter.py
│   │           │   ├── to_process.py
│   │           │   └── to_thread.py
│   │           ├── anyio-4.12.1.dist-info
│   │           │   ├── entry_points.txt
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── certifi
│   │           │   ├── cacert.pem
│   │           │   ├── core.py
│   │           │   ├── __init__.py
│   │           │   ├── __main__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── core.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   └── __main__.cpython-314.pyc
│   │           │   └── py.typed
│   │           ├── certifi-2026.1.4.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── charset_normalizer
│   │           │   ├── api.py
│   │           │   ├── cd.py
│   │           │   ├── cli
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __main__.py
│   │           │   │   └── __pycache__
│   │           │   │       ├── __init__.cpython-314.pyc
│   │           │   │       └── __main__.cpython-314.pyc
│   │           │   ├── constant.py
│   │           │   ├── __init__.py
│   │           │   ├── legacy.py
│   │           │   ├── __main__.py
│   │           │   ├── md.cpython-314-x86_64-linux-gnu.so
│   │           │   ├── md__mypyc.cpython-314-x86_64-linux-gnu.so
│   │           │   ├── md.py
│   │           │   ├── models.py
│   │           │   ├── __pycache__
│   │           │   │   ├── api.cpython-314.pyc
│   │           │   │   ├── cd.cpython-314.pyc
│   │           │   │   ├── constant.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── legacy.cpython-314.pyc
│   │           │   │   ├── __main__.cpython-314.pyc
│   │           │   │   ├── md.cpython-314.pyc
│   │           │   │   ├── models.cpython-314.pyc
│   │           │   │   ├── utils.cpython-314.pyc
│   │           │   │   └── version.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── utils.py
│   │           │   └── version.py
│   │           ├── charset_normalizer-3.4.4.dist-info
│   │           │   ├── entry_points.txt
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── google
│   │           │   ├── protobuf
│   │           │   │   ├── any_pb2.py
│   │           │   │   ├── any.py
│   │           │   │   ├── api_pb2.py
│   │           │   │   ├── compiler
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── plugin_pb2.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       ├── __init__.cpython-314.pyc
│   │           │   │   │       └── plugin_pb2.cpython-314.pyc
│   │           │   │   ├── descriptor_database.py
│   │           │   │   ├── descriptor_pb2.py
│   │           │   │   ├── descriptor_pool.py
│   │           │   │   ├── descriptor.py
│   │           │   │   ├── duration_pb2.py
│   │           │   │   ├── duration.py
│   │           │   │   ├── empty_pb2.py
│   │           │   │   ├── field_mask_pb2.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── internal
│   │           │   │   │   ├── api_implementation.py
│   │           │   │   │   ├── builder.py
│   │           │   │   │   ├── containers.py
│   │           │   │   │   ├── decoder.py
│   │           │   │   │   ├── encoder.py
│   │           │   │   │   ├── enum_type_wrapper.py
│   │           │   │   │   ├── extension_dict.py
│   │           │   │   │   ├── field_mask.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── message_listener.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── api_implementation.cpython-314.pyc
│   │           │   │   │   │   ├── builder.cpython-314.pyc
│   │           │   │   │   │   ├── containers.cpython-314.pyc
│   │           │   │   │   │   ├── decoder.cpython-314.pyc
│   │           │   │   │   │   ├── encoder.cpython-314.pyc
│   │           │   │   │   │   ├── enum_type_wrapper.cpython-314.pyc
│   │           │   │   │   │   ├── extension_dict.cpython-314.pyc
│   │           │   │   │   │   ├── field_mask.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── message_listener.cpython-314.pyc
│   │           │   │   │   │   ├── python_edition_defaults.cpython-314.pyc
│   │           │   │   │   │   ├── python_message.cpython-314.pyc
│   │           │   │   │   │   ├── testing_refleaks.cpython-314.pyc
│   │           │   │   │   │   ├── type_checkers.cpython-314.pyc
│   │           │   │   │   │   ├── well_known_types.cpython-314.pyc
│   │           │   │   │   │   └── wire_format.cpython-314.pyc
│   │           │   │   │   ├── python_edition_defaults.py
│   │           │   │   │   ├── python_message.py
│   │           │   │   │   ├── testing_refleaks.py
│   │           │   │   │   ├── type_checkers.py
│   │           │   │   │   ├── well_known_types.py
│   │           │   │   │   └── wire_format.py
│   │           │   │   ├── json_format.py
│   │           │   │   ├── message_factory.py
│   │           │   │   ├── message.py
│   │           │   │   ├── proto_builder.py
│   │           │   │   ├── proto_json.py
│   │           │   │   ├── proto.py
│   │           │   │   ├── proto_text.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── any.cpython-314.pyc
│   │           │   │   │   ├── any_pb2.cpython-314.pyc
│   │           │   │   │   ├── api_pb2.cpython-314.pyc
│   │           │   │   │   ├── descriptor.cpython-314.pyc
│   │           │   │   │   ├── descriptor_database.cpython-314.pyc
│   │           │   │   │   ├── descriptor_pb2.cpython-314.pyc
│   │           │   │   │   ├── descriptor_pool.cpython-314.pyc
│   │           │   │   │   ├── duration.cpython-314.pyc
│   │           │   │   │   ├── duration_pb2.cpython-314.pyc
│   │           │   │   │   ├── empty_pb2.cpython-314.pyc
│   │           │   │   │   ├── field_mask_pb2.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── json_format.cpython-314.pyc
│   │           │   │   │   ├── message.cpython-314.pyc
│   │           │   │   │   ├── message_factory.cpython-314.pyc
│   │           │   │   │   ├── proto_builder.cpython-314.pyc
│   │           │   │   │   ├── proto.cpython-314.pyc
│   │           │   │   │   ├── proto_json.cpython-314.pyc
│   │           │   │   │   ├── proto_text.cpython-314.pyc
│   │           │   │   │   ├── reflection.cpython-314.pyc
│   │           │   │   │   ├── runtime_version.cpython-314.pyc
│   │           │   │   │   ├── service_reflection.cpython-314.pyc
│   │           │   │   │   ├── source_context_pb2.cpython-314.pyc
│   │           │   │   │   ├── struct_pb2.cpython-314.pyc
│   │           │   │   │   ├── symbol_database.cpython-314.pyc
│   │           │   │   │   ├── text_encoding.cpython-314.pyc
│   │           │   │   │   ├── text_format.cpython-314.pyc
│   │           │   │   │   ├── timestamp.cpython-314.pyc
│   │           │   │   │   ├── timestamp_pb2.cpython-314.pyc
│   │           │   │   │   ├── type_pb2.cpython-314.pyc
│   │           │   │   │   ├── unknown_fields.cpython-314.pyc
│   │           │   │   │   └── wrappers_pb2.cpython-314.pyc
│   │           │   │   ├── pyext
│   │           │   │   │   ├── cpp_message.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       ├── cpp_message.cpython-314.pyc
│   │           │   │   │       └── __init__.cpython-314.pyc
│   │           │   │   ├── reflection.py
│   │           │   │   ├── runtime_version.py
│   │           │   │   ├── service_reflection.py
│   │           │   │   ├── source_context_pb2.py
│   │           │   │   ├── struct_pb2.py
│   │           │   │   ├── symbol_database.py
│   │           │   │   ├── testdata
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       └── __init__.cpython-314.pyc
│   │           │   │   ├── text_encoding.py
│   │           │   │   ├── text_format.py
│   │           │   │   ├── timestamp_pb2.py
│   │           │   │   ├── timestamp.py
│   │           │   │   ├── type_pb2.py
│   │           │   │   ├── unknown_fields.py
│   │           │   │   ├── util
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       └── __init__.cpython-314.pyc
│   │           │   │   └── wrappers_pb2.py
│   │           │   └── _upb
│   │           │       └── _message.abi3.so
│   │           ├── grpc
│   │           │   ├── aio
│   │           │   │   ├── _base_call.py
│   │           │   │   ├── _base_channel.py
│   │           │   │   ├── _base_server.py
│   │           │   │   ├── _call.py
│   │           │   │   ├── _channel.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── _interceptor.py
│   │           │   │   ├── _metadata.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _base_call.cpython-314.pyc
│   │           │   │   │   ├── _base_channel.cpython-314.pyc
│   │           │   │   │   ├── _base_server.cpython-314.pyc
│   │           │   │   │   ├── _call.cpython-314.pyc
│   │           │   │   │   ├── _channel.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _interceptor.cpython-314.pyc
│   │           │   │   │   ├── _metadata.cpython-314.pyc
│   │           │   │   │   ├── _server.cpython-314.pyc
│   │           │   │   │   ├── _typing.cpython-314.pyc
│   │           │   │   │   └── _utils.cpython-314.pyc
│   │           │   │   ├── _server.py
│   │           │   │   ├── _typing.py
│   │           │   │   └── _utils.py
│   │           │   ├── _auth.py
│   │           │   ├── beta
│   │           │   │   ├── _client_adaptations.py
│   │           │   │   ├── implementations.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── interfaces.py
│   │           │   │   ├── _metadata.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _client_adaptations.cpython-314.pyc
│   │           │   │   │   ├── implementations.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── interfaces.cpython-314.pyc
│   │           │   │   │   ├── _metadata.cpython-314.pyc
│   │           │   │   │   ├── _server_adaptations.cpython-314.pyc
│   │           │   │   │   └── utilities.cpython-314.pyc
│   │           │   │   ├── _server_adaptations.py
│   │           │   │   └── utilities.py
│   │           │   ├── _channel.py
│   │           │   ├── _common.py
│   │           │   ├── _compression.py
│   │           │   ├── _cython
│   │           │   │   ├── _credentials
│   │           │   │   │   └── roots.pem
│   │           │   │   ├── _cygrpc
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       └── __init__.cpython-314.pyc
│   │           │   │   ├── cygrpc.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── __init__.py
│   │           │   │   └── __pycache__
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── experimental
│   │           │   │   ├── aio
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       └── __init__.cpython-314.pyc
│   │           │   │   ├── gevent.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── gevent.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── session_cache.cpython-314.pyc
│   │           │   │   └── session_cache.py
│   │           │   ├── framework
│   │           │   │   ├── common
│   │           │   │   │   ├── cardinality.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── cardinality.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   └── style.cpython-314.pyc
│   │           │   │   │   └── style.py
│   │           │   │   ├── foundation
│   │           │   │   │   ├── abandonment.py
│   │           │   │   │   ├── callable_util.py
│   │           │   │   │   ├── future.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── logging_pool.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── abandonment.cpython-314.pyc
│   │           │   │   │   │   ├── callable_util.cpython-314.pyc
│   │           │   │   │   │   ├── future.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── logging_pool.cpython-314.pyc
│   │           │   │   │   │   ├── stream.cpython-314.pyc
│   │           │   │   │   │   └── stream_util.cpython-314.pyc
│   │           │   │   │   ├── stream.py
│   │           │   │   │   └── stream_util.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── interfaces
│   │           │   │   │   ├── base
│   │           │   │   │   │   ├── base.py
│   │           │   │   │   │   ├── __init__.py
│   │           │   │   │   │   ├── __pycache__
│   │           │   │   │   │   │   ├── base.cpython-314.pyc
│   │           │   │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   │   └── utilities.cpython-314.pyc
│   │           │   │   │   │   └── utilities.py
│   │           │   │   │   ├── face
│   │           │   │   │   │   ├── face.py
│   │           │   │   │   │   ├── __init__.py
│   │           │   │   │   │   ├── __pycache__
│   │           │   │   │   │   │   ├── face.cpython-314.pyc
│   │           │   │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   │   └── utilities.cpython-314.pyc
│   │           │   │   │   │   └── utilities.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       └── __init__.cpython-314.pyc
│   │           │   │   └── __pycache__
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── _grpcio_metadata.py
│   │           │   ├── __init__.py
│   │           │   ├── _interceptor.py
│   │           │   ├── _observability.py
│   │           │   ├── _plugin_wrapping.py
│   │           │   ├── __pycache__
│   │           │   │   ├── _auth.cpython-314.pyc
│   │           │   │   ├── _channel.cpython-314.pyc
│   │           │   │   ├── _common.cpython-314.pyc
│   │           │   │   ├── _compression.cpython-314.pyc
│   │           │   │   ├── _grpcio_metadata.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── _interceptor.cpython-314.pyc
│   │           │   │   ├── _observability.cpython-314.pyc
│   │           │   │   ├── _plugin_wrapping.cpython-314.pyc
│   │           │   │   ├── _runtime_protos.cpython-314.pyc
│   │           │   │   ├── _server.cpython-314.pyc
│   │           │   │   ├── _simple_stubs.cpython-314.pyc
│   │           │   │   ├── _typing.cpython-314.pyc
│   │           │   │   └── _utilities.cpython-314.pyc
│   │           │   ├── _runtime_protos.py
│   │           │   ├── _server.py
│   │           │   ├── _simple_stubs.py
│   │           │   ├── _typing.py
│   │           │   └── _utilities.py
│   │           ├── grpcio-1.78.1.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── h11
│   │           │   ├── _abnf.py
│   │           │   ├── _connection.py
│   │           │   ├── _events.py
│   │           │   ├── _headers.py
│   │           │   ├── __init__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── _abnf.cpython-314.pyc
│   │           │   │   ├── _connection.cpython-314.pyc
│   │           │   │   ├── _events.cpython-314.pyc
│   │           │   │   ├── _headers.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── _readers.cpython-314.pyc
│   │           │   │   ├── _receivebuffer.cpython-314.pyc
│   │           │   │   ├── _state.cpython-314.pyc
│   │           │   │   ├── _util.cpython-314.pyc
│   │           │   │   ├── _version.cpython-314.pyc
│   │           │   │   └── _writers.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── _readers.py
│   │           │   ├── _receivebuffer.py
│   │           │   ├── _state.py
│   │           │   ├── _util.py
│   │           │   ├── _version.py
│   │           │   └── _writers.py
│   │           ├── h11-0.16.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE.txt
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── h2
│   │           │   ├── config.py
│   │           │   ├── connection.py
│   │           │   ├── errors.py
│   │           │   ├── events.py
│   │           │   ├── exceptions.py
│   │           │   ├── frame_buffer.py
│   │           │   ├── __init__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── config.cpython-314.pyc
│   │           │   │   ├── connection.cpython-314.pyc
│   │           │   │   ├── errors.cpython-314.pyc
│   │           │   │   ├── events.cpython-314.pyc
│   │           │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   ├── frame_buffer.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── settings.cpython-314.pyc
│   │           │   │   ├── stream.cpython-314.pyc
│   │           │   │   ├── utilities.cpython-314.pyc
│   │           │   │   └── windows.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── settings.py
│   │           │   ├── stream.py
│   │           │   ├── utilities.py
│   │           │   └── windows.py
│   │           ├── h2-4.3.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── hpack
│   │           │   ├── exceptions.py
│   │           │   ├── hpack.py
│   │           │   ├── huffman_constants.py
│   │           │   ├── huffman.py
│   │           │   ├── huffman_table.py
│   │           │   ├── __init__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   ├── hpack.cpython-314.pyc
│   │           │   │   ├── huffman_constants.cpython-314.pyc
│   │           │   │   ├── huffman.cpython-314.pyc
│   │           │   │   ├── huffman_table.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── struct.cpython-314.pyc
│   │           │   │   └── table.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── struct.py
│   │           │   └── table.py
│   │           ├── hpack-4.1.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── httpcore
│   │           │   ├── _api.py
│   │           │   ├── _async
│   │           │   │   ├── connection_pool.py
│   │           │   │   ├── connection.py
│   │           │   │   ├── http11.py
│   │           │   │   ├── http2.py
│   │           │   │   ├── http_proxy.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── interfaces.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── connection.cpython-314.pyc
│   │           │   │   │   ├── connection_pool.cpython-314.pyc
│   │           │   │   │   ├── http11.cpython-314.pyc
│   │           │   │   │   ├── http2.cpython-314.pyc
│   │           │   │   │   ├── http_proxy.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── interfaces.cpython-314.pyc
│   │           │   │   │   └── socks_proxy.cpython-314.pyc
│   │           │   │   └── socks_proxy.py
│   │           │   ├── _backends
│   │           │   │   ├── anyio.py
│   │           │   │   ├── auto.py
│   │           │   │   ├── base.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── mock.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── anyio.cpython-314.pyc
│   │           │   │   │   ├── auto.cpython-314.pyc
│   │           │   │   │   ├── base.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── mock.cpython-314.pyc
│   │           │   │   │   ├── sync.cpython-314.pyc
│   │           │   │   │   └── trio.cpython-314.pyc
│   │           │   │   ├── sync.py
│   │           │   │   └── trio.py
│   │           │   ├── _exceptions.py
│   │           │   ├── __init__.py
│   │           │   ├── _models.py
│   │           │   ├── __pycache__
│   │           │   │   ├── _api.cpython-314.pyc
│   │           │   │   ├── _exceptions.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── _models.cpython-314.pyc
│   │           │   │   ├── _ssl.cpython-314.pyc
│   │           │   │   ├── _synchronization.cpython-314.pyc
│   │           │   │   ├── _trace.cpython-314.pyc
│   │           │   │   └── _utils.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── _ssl.py
│   │           │   ├── _sync
│   │           │   │   ├── connection_pool.py
│   │           │   │   ├── connection.py
│   │           │   │   ├── http11.py
│   │           │   │   ├── http2.py
│   │           │   │   ├── http_proxy.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── interfaces.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── connection.cpython-314.pyc
│   │           │   │   │   ├── connection_pool.cpython-314.pyc
│   │           │   │   │   ├── http11.cpython-314.pyc
│   │           │   │   │   ├── http2.cpython-314.pyc
│   │           │   │   │   ├── http_proxy.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── interfaces.cpython-314.pyc
│   │           │   │   │   └── socks_proxy.cpython-314.pyc
│   │           │   │   └── socks_proxy.py
│   │           │   ├── _synchronization.py
│   │           │   ├── _trace.py
│   │           │   └── _utils.py
│   │           ├── httpcore-1.0.9.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE.md
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── httpx
│   │           │   ├── _api.py
│   │           │   ├── _auth.py
│   │           │   ├── _client.py
│   │           │   ├── _config.py
│   │           │   ├── _content.py
│   │           │   ├── _decoders.py
│   │           │   ├── _exceptions.py
│   │           │   ├── __init__.py
│   │           │   ├── _main.py
│   │           │   ├── _models.py
│   │           │   ├── _multipart.py
│   │           │   ├── __pycache__
│   │           │   │   ├── _api.cpython-314.pyc
│   │           │   │   ├── _auth.cpython-314.pyc
│   │           │   │   ├── _client.cpython-314.pyc
│   │           │   │   ├── _config.cpython-314.pyc
│   │           │   │   ├── _content.cpython-314.pyc
│   │           │   │   ├── _decoders.cpython-314.pyc
│   │           │   │   ├── _exceptions.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── _main.cpython-314.pyc
│   │           │   │   ├── _models.cpython-314.pyc
│   │           │   │   ├── _multipart.cpython-314.pyc
│   │           │   │   ├── _status_codes.cpython-314.pyc
│   │           │   │   ├── _types.cpython-314.pyc
│   │           │   │   ├── _urlparse.cpython-314.pyc
│   │           │   │   ├── _urls.cpython-314.pyc
│   │           │   │   ├── _utils.cpython-314.pyc
│   │           │   │   └── __version__.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── _status_codes.py
│   │           │   ├── _transports
│   │           │   │   ├── asgi.py
│   │           │   │   ├── base.py
│   │           │   │   ├── default.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── mock.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── asgi.cpython-314.pyc
│   │           │   │   │   ├── base.cpython-314.pyc
│   │           │   │   │   ├── default.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── mock.cpython-314.pyc
│   │           │   │   │   └── wsgi.cpython-314.pyc
│   │           │   │   └── wsgi.py
│   │           │   ├── _types.py
│   │           │   ├── _urlparse.py
│   │           │   ├── _urls.py
│   │           │   ├── _utils.py
│   │           │   └── __version__.py
│   │           ├── httpx-0.28.1.dist-info
│   │           │   ├── entry_points.txt
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE.md
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── hyperframe
│   │           │   ├── exceptions.py
│   │           │   ├── flags.py
│   │           │   ├── frame.py
│   │           │   ├── __init__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   ├── flags.cpython-314.pyc
│   │           │   │   ├── frame.cpython-314.pyc
│   │           │   │   └── __init__.cpython-314.pyc
│   │           │   └── py.typed
│   │           ├── hyperframe-6.1.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── idna
│   │           │   ├── codec.py
│   │           │   ├── compat.py
│   │           │   ├── core.py
│   │           │   ├── idnadata.py
│   │           │   ├── __init__.py
│   │           │   ├── intranges.py
│   │           │   ├── package_data.py
│   │           │   ├── __pycache__
│   │           │   │   ├── codec.cpython-314.pyc
│   │           │   │   ├── compat.cpython-314.pyc
│   │           │   │   ├── core.cpython-314.pyc
│   │           │   │   ├── idnadata.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── intranges.cpython-314.pyc
│   │           │   │   ├── package_data.cpython-314.pyc
│   │           │   │   └── uts46data.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   └── uts46data.py
│   │           ├── idna-3.11.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE.md
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── numpy
│   │           │   ├── _array_api_info.py
│   │           │   ├── _array_api_info.pyi
│   │           │   ├── char
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   └── __pycache__
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── __config__.py
│   │           │   ├── __config__.pyi
│   │           │   ├── _configtool.py
│   │           │   ├── _configtool.pyi
│   │           │   ├── conftest.py
│   │           │   ├── _core
│   │           │   │   ├── _add_newdocs.py
│   │           │   │   ├── _add_newdocs.pyi
│   │           │   │   ├── _add_newdocs_scalars.py
│   │           │   │   ├── _add_newdocs_scalars.pyi
│   │           │   │   ├── arrayprint.py
│   │           │   │   ├── arrayprint.pyi
│   │           │   │   ├── _asarray.py
│   │           │   │   ├── _asarray.pyi
│   │           │   │   ├── cversions.py
│   │           │   │   ├── defchararray.py
│   │           │   │   ├── defchararray.pyi
│   │           │   │   ├── _dtype_ctypes.py
│   │           │   │   ├── _dtype_ctypes.pyi
│   │           │   │   ├── _dtype.py
│   │           │   │   ├── _dtype.pyi
│   │           │   │   ├── einsumfunc.py
│   │           │   │   ├── einsumfunc.pyi
│   │           │   │   ├── _exceptions.py
│   │           │   │   ├── _exceptions.pyi
│   │           │   │   ├── fromnumeric.py
│   │           │   │   ├── fromnumeric.pyi
│   │           │   │   ├── function_base.py
│   │           │   │   ├── function_base.pyi
│   │           │   │   ├── getlimits.py
│   │           │   │   ├── getlimits.pyi
│   │           │   │   ├── include
│   │           │   │   │   └── numpy
│   │           │   │   │       ├── arrayobject.h
│   │           │   │   │       ├── arrayscalars.h
│   │           │   │   │       ├── dtype_api.h
│   │           │   │   │       ├── halffloat.h
│   │           │   │   │       ├── __multiarray_api.c
│   │           │   │   │       ├── __multiarray_api.h
│   │           │   │   │       ├── ndarrayobject.h
│   │           │   │   │       ├── ndarraytypes.h
│   │           │   │   │       ├── _neighborhood_iterator_imp.h
│   │           │   │   │       ├── npy_2_compat.h
│   │           │   │   │       ├── npy_2_complexcompat.h
│   │           │   │   │       ├── npy_3kcompat.h
│   │           │   │   │       ├── npy_common.h
│   │           │   │   │       ├── npy_cpu.h
│   │           │   │   │       ├── npy_endian.h
│   │           │   │   │       ├── npy_math.h
│   │           │   │   │       ├── npy_no_deprecated_api.h
│   │           │   │   │       ├── npy_os.h
│   │           │   │   │       ├── _numpyconfig.h
│   │           │   │   │       ├── numpyconfig.h
│   │           │   │   │       ├── _public_dtype_api_table.h
│   │           │   │   │       ├── random
│   │           │   │   │       │   ├── bitgen.h
│   │           │   │   │       │   ├── distributions.h
│   │           │   │   │       │   ├── libdivide.h
│   │           │   │   │       │   └── LICENSE.txt
│   │           │   │   │       ├── __ufunc_api.c
│   │           │   │   │       ├── __ufunc_api.h
│   │           │   │   │       ├── ufuncobject.h
│   │           │   │   │       └── utils.h
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── _internal.py
│   │           │   │   ├── _internal.pyi
│   │           │   │   ├── lib
│   │           │   │   │   ├── libnpymath.a
│   │           │   │   │   ├── npy-pkg-config
│   │           │   │   │   │   ├── mlib.ini
│   │           │   │   │   │   └── npymath.ini
│   │           │   │   │   └── pkgconfig
│   │           │   │   │       └── numpy.pc
│   │           │   │   ├── memmap.py
│   │           │   │   ├── memmap.pyi
│   │           │   │   ├── _methods.py
│   │           │   │   ├── _methods.pyi
│   │           │   │   ├── multiarray.py
│   │           │   │   ├── multiarray.pyi
│   │           │   │   ├── _multiarray_tests.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _multiarray_umath.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── numeric.py
│   │           │   │   ├── numeric.pyi
│   │           │   │   ├── numerictypes.py
│   │           │   │   ├── numerictypes.pyi
│   │           │   │   ├── _operand_flag_tests.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── overrides.py
│   │           │   │   ├── overrides.pyi
│   │           │   │   ├── printoptions.py
│   │           │   │   ├── printoptions.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _add_newdocs.cpython-314.pyc
│   │           │   │   │   ├── _add_newdocs_scalars.cpython-314.pyc
│   │           │   │   │   ├── arrayprint.cpython-314.pyc
│   │           │   │   │   ├── _asarray.cpython-314.pyc
│   │           │   │   │   ├── cversions.cpython-314.pyc
│   │           │   │   │   ├── defchararray.cpython-314.pyc
│   │           │   │   │   ├── _dtype.cpython-314.pyc
│   │           │   │   │   ├── _dtype_ctypes.cpython-314.pyc
│   │           │   │   │   ├── einsumfunc.cpython-314.pyc
│   │           │   │   │   ├── _exceptions.cpython-314.pyc
│   │           │   │   │   ├── fromnumeric.cpython-314.pyc
│   │           │   │   │   ├── function_base.cpython-314.pyc
│   │           │   │   │   ├── getlimits.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _internal.cpython-314.pyc
│   │           │   │   │   ├── memmap.cpython-314.pyc
│   │           │   │   │   ├── _methods.cpython-314.pyc
│   │           │   │   │   ├── multiarray.cpython-314.pyc
│   │           │   │   │   ├── numeric.cpython-314.pyc
│   │           │   │   │   ├── numerictypes.cpython-314.pyc
│   │           │   │   │   ├── overrides.cpython-314.pyc
│   │           │   │   │   ├── printoptions.cpython-314.pyc
│   │           │   │   │   ├── records.cpython-314.pyc
│   │           │   │   │   ├── shape_base.cpython-314.pyc
│   │           │   │   │   ├── _string_helpers.cpython-314.pyc
│   │           │   │   │   ├── strings.cpython-314.pyc
│   │           │   │   │   ├── _type_aliases.cpython-314.pyc
│   │           │   │   │   ├── _ufunc_config.cpython-314.pyc
│   │           │   │   │   └── umath.cpython-314.pyc
│   │           │   │   ├── _rational_tests.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── records.py
│   │           │   │   ├── records.pyi
│   │           │   │   ├── shape_base.py
│   │           │   │   ├── shape_base.pyi
│   │           │   │   ├── _simd.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _simd.pyi
│   │           │   │   ├── _string_helpers.py
│   │           │   │   ├── _string_helpers.pyi
│   │           │   │   ├── strings.py
│   │           │   │   ├── strings.pyi
│   │           │   │   ├── _struct_ufunc_tests.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── tests
│   │           │   │   │   ├── data
│   │           │   │   │   │   ├── astype_copy.pkl
│   │           │   │   │   │   ├── generate_umath_validation_data.cpp
│   │           │   │   │   │   ├── recarray_from_file.fits
│   │           │   │   │   │   ├── umath-validation-set-arccos.csv
│   │           │   │   │   │   ├── umath-validation-set-arccosh.csv
│   │           │   │   │   │   ├── umath-validation-set-arcsin.csv
│   │           │   │   │   │   ├── umath-validation-set-arcsinh.csv
│   │           │   │   │   │   ├── umath-validation-set-arctan.csv
│   │           │   │   │   │   ├── umath-validation-set-arctanh.csv
│   │           │   │   │   │   ├── umath-validation-set-cbrt.csv
│   │           │   │   │   │   ├── umath-validation-set-cos.csv
│   │           │   │   │   │   ├── umath-validation-set-cosh.csv
│   │           │   │   │   │   ├── umath-validation-set-exp2.csv
│   │           │   │   │   │   ├── umath-validation-set-exp.csv
│   │           │   │   │   │   ├── umath-validation-set-expm1.csv
│   │           │   │   │   │   ├── umath-validation-set-log10.csv
│   │           │   │   │   │   ├── umath-validation-set-log1p.csv
│   │           │   │   │   │   ├── umath-validation-set-log2.csv
│   │           │   │   │   │   ├── umath-validation-set-log.csv
│   │           │   │   │   │   ├── umath-validation-set-README.txt
│   │           │   │   │   │   ├── umath-validation-set-sin.csv
│   │           │   │   │   │   ├── umath-validation-set-sinh.csv
│   │           │   │   │   │   ├── umath-validation-set-tan.csv
│   │           │   │   │   │   └── umath-validation-set-tanh.csv
│   │           │   │   │   ├── examples
│   │           │   │   │   │   ├── cython
│   │           │   │   │   │   │   ├── checks.pyx
│   │           │   │   │   │   │   ├── meson.build
│   │           │   │   │   │   │   ├── __pycache__
│   │           │   │   │   │   │   │   └── setup.cpython-314.pyc
│   │           │   │   │   │   │   └── setup.py
│   │           │   │   │   │   └── limited_api
│   │           │   │   │   │       ├── limited_api1.c
│   │           │   │   │   │       ├── limited_api2.pyx
│   │           │   │   │   │       ├── limited_api_latest.c
│   │           │   │   │   │       ├── meson.build
│   │           │   │   │   │       ├── __pycache__
│   │           │   │   │   │       │   └── setup.cpython-314.pyc
│   │           │   │   │   │       └── setup.py
│   │           │   │   │   ├── _locales.py
│   │           │   │   │   ├── _natype.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── _locales.cpython-314.pyc
│   │           │   │   │   │   ├── _natype.cpython-314.pyc
│   │           │   │   │   │   ├── test_abc.cpython-314.pyc
│   │           │   │   │   │   ├── test_api.cpython-314.pyc
│   │           │   │   │   │   ├── test_argparse.cpython-314.pyc
│   │           │   │   │   │   ├── test_array_api_info.cpython-314.pyc
│   │           │   │   │   │   ├── test_array_coercion.cpython-314.pyc
│   │           │   │   │   │   ├── test_array_interface.cpython-314.pyc
│   │           │   │   │   │   ├── test_arraymethod.cpython-314.pyc
│   │           │   │   │   │   ├── test_arrayobject.cpython-314.pyc
│   │           │   │   │   │   ├── test_arrayprint.cpython-314.pyc
│   │           │   │   │   │   ├── test_casting_floatingpoint_errors.cpython-314.pyc
│   │           │   │   │   │   ├── test_casting_unittests.cpython-314.pyc
│   │           │   │   │   │   ├── test_conversion_utils.cpython-314.pyc
│   │           │   │   │   │   ├── test_cpu_dispatcher.cpython-314.pyc
│   │           │   │   │   │   ├── test_cpu_features.cpython-314.pyc
│   │           │   │   │   │   ├── test_custom_dtypes.cpython-314.pyc
│   │           │   │   │   │   ├── test_cython.cpython-314.pyc
│   │           │   │   │   │   ├── test_datetime.cpython-314.pyc
│   │           │   │   │   │   ├── test_defchararray.cpython-314.pyc
│   │           │   │   │   │   ├── test_deprecations.cpython-314.pyc
│   │           │   │   │   │   ├── test_dlpack.cpython-314.pyc
│   │           │   │   │   │   ├── test_dtype.cpython-314.pyc
│   │           │   │   │   │   ├── test_einsum.cpython-314.pyc
│   │           │   │   │   │   ├── test_errstate.cpython-314.pyc
│   │           │   │   │   │   ├── test__exceptions.cpython-314.pyc
│   │           │   │   │   │   ├── test_extint128.cpython-314.pyc
│   │           │   │   │   │   ├── test_finfo.cpython-314.pyc
│   │           │   │   │   │   ├── test_function_base.cpython-314.pyc
│   │           │   │   │   │   ├── test_getlimits.cpython-314.pyc
│   │           │   │   │   │   ├── test_half.cpython-314.pyc
│   │           │   │   │   │   ├── test_hashtable.cpython-314.pyc
│   │           │   │   │   │   ├── test_indexerrors.cpython-314.pyc
│   │           │   │   │   │   ├── test_indexing.cpython-314.pyc
│   │           │   │   │   │   ├── test_item_selection.cpython-314.pyc
│   │           │   │   │   │   ├── test_limited_api.cpython-314.pyc
│   │           │   │   │   │   ├── test_longdouble.cpython-314.pyc
│   │           │   │   │   │   ├── test_memmap.cpython-314.pyc
│   │           │   │   │   │   ├── test_mem_overlap.cpython-314.pyc
│   │           │   │   │   │   ├── test_mem_policy.cpython-314.pyc
│   │           │   │   │   │   ├── test_multiarray.cpython-314.pyc
│   │           │   │   │   │   ├── test_multiprocessing.cpython-314.pyc
│   │           │   │   │   │   ├── test_multithreading.cpython-314.pyc
│   │           │   │   │   │   ├── test_nditer.cpython-314.pyc
│   │           │   │   │   │   ├── test_nep50_promotions.cpython-314.pyc
│   │           │   │   │   │   ├── test_numeric.cpython-314.pyc
│   │           │   │   │   │   ├── test_numerictypes.cpython-314.pyc
│   │           │   │   │   │   ├── test_overrides.cpython-314.pyc
│   │           │   │   │   │   ├── test_print.cpython-314.pyc
│   │           │   │   │   │   ├── test_protocols.cpython-314.pyc
│   │           │   │   │   │   ├── test_records.cpython-314.pyc
│   │           │   │   │   │   ├── test_regression.cpython-314.pyc
│   │           │   │   │   │   ├── test_scalarbuffer.cpython-314.pyc
│   │           │   │   │   │   ├── test_scalar_ctors.cpython-314.pyc
│   │           │   │   │   │   ├── test_scalarinherit.cpython-314.pyc
│   │           │   │   │   │   ├── test_scalarmath.cpython-314.pyc
│   │           │   │   │   │   ├── test_scalar_methods.cpython-314.pyc
│   │           │   │   │   │   ├── test_scalarprint.cpython-314.pyc
│   │           │   │   │   │   ├── test_shape_base.cpython-314.pyc
│   │           │   │   │   │   ├── test_simd.cpython-314.pyc
│   │           │   │   │   │   ├── test_simd_module.cpython-314.pyc
│   │           │   │   │   │   ├── test_stringdtype.cpython-314.pyc
│   │           │   │   │   │   ├── test_strings.cpython-314.pyc
│   │           │   │   │   │   ├── test_ufunc.cpython-314.pyc
│   │           │   │   │   │   ├── test_umath_accuracy.cpython-314.pyc
│   │           │   │   │   │   ├── test_umath_complex.cpython-314.pyc
│   │           │   │   │   │   ├── test_umath.cpython-314.pyc
│   │           │   │   │   │   └── test_unicode.cpython-314.pyc
│   │           │   │   │   ├── test_abc.py
│   │           │   │   │   ├── test_api.py
│   │           │   │   │   ├── test_argparse.py
│   │           │   │   │   ├── test_array_api_info.py
│   │           │   │   │   ├── test_array_coercion.py
│   │           │   │   │   ├── test_array_interface.py
│   │           │   │   │   ├── test_arraymethod.py
│   │           │   │   │   ├── test_arrayobject.py
│   │           │   │   │   ├── test_arrayprint.py
│   │           │   │   │   ├── test_casting_floatingpoint_errors.py
│   │           │   │   │   ├── test_casting_unittests.py
│   │           │   │   │   ├── test_conversion_utils.py
│   │           │   │   │   ├── test_cpu_dispatcher.py
│   │           │   │   │   ├── test_cpu_features.py
│   │           │   │   │   ├── test_custom_dtypes.py
│   │           │   │   │   ├── test_cython.py
│   │           │   │   │   ├── test_datetime.py
│   │           │   │   │   ├── test_defchararray.py
│   │           │   │   │   ├── test_deprecations.py
│   │           │   │   │   ├── test_dlpack.py
│   │           │   │   │   ├── test_dtype.py
│   │           │   │   │   ├── test_einsum.py
│   │           │   │   │   ├── test_errstate.py
│   │           │   │   │   ├── test__exceptions.py
│   │           │   │   │   ├── test_extint128.py
│   │           │   │   │   ├── test_finfo.py
│   │           │   │   │   ├── test_function_base.py
│   │           │   │   │   ├── test_getlimits.py
│   │           │   │   │   ├── test_half.py
│   │           │   │   │   ├── test_hashtable.py
│   │           │   │   │   ├── test_indexerrors.py
│   │           │   │   │   ├── test_indexing.py
│   │           │   │   │   ├── test_item_selection.py
│   │           │   │   │   ├── test_limited_api.py
│   │           │   │   │   ├── test_longdouble.py
│   │           │   │   │   ├── test_memmap.py
│   │           │   │   │   ├── test_mem_overlap.py
│   │           │   │   │   ├── test_mem_policy.py
│   │           │   │   │   ├── test_multiarray.py
│   │           │   │   │   ├── test_multiprocessing.py
│   │           │   │   │   ├── test_multithreading.py
│   │           │   │   │   ├── test_nditer.py
│   │           │   │   │   ├── test_nep50_promotions.py
│   │           │   │   │   ├── test_numeric.py
│   │           │   │   │   ├── test_numerictypes.py
│   │           │   │   │   ├── test_overrides.py
│   │           │   │   │   ├── test_print.py
│   │           │   │   │   ├── test_protocols.py
│   │           │   │   │   ├── test_records.py
│   │           │   │   │   ├── test_regression.py
│   │           │   │   │   ├── test_scalarbuffer.py
│   │           │   │   │   ├── test_scalar_ctors.py
│   │           │   │   │   ├── test_scalarinherit.py
│   │           │   │   │   ├── test_scalarmath.py
│   │           │   │   │   ├── test_scalar_methods.py
│   │           │   │   │   ├── test_scalarprint.py
│   │           │   │   │   ├── test_shape_base.py
│   │           │   │   │   ├── test_simd_module.py
│   │           │   │   │   ├── test_simd.py
│   │           │   │   │   ├── test_stringdtype.py
│   │           │   │   │   ├── test_strings.py
│   │           │   │   │   ├── test_ufunc.py
│   │           │   │   │   ├── test_umath_accuracy.py
│   │           │   │   │   ├── test_umath_complex.py
│   │           │   │   │   ├── test_umath.py
│   │           │   │   │   └── test_unicode.py
│   │           │   │   ├── _type_aliases.py
│   │           │   │   ├── _type_aliases.pyi
│   │           │   │   ├── _ufunc_config.py
│   │           │   │   ├── _ufunc_config.pyi
│   │           │   │   ├── umath.py
│   │           │   │   ├── umath.pyi
│   │           │   │   ├── _umath_tests.cpython-314-x86_64-linux-gnu.so
│   │           │   │   └── _umath_tests.pyi
│   │           │   ├── core
│   │           │   │   ├── arrayprint.py
│   │           │   │   ├── defchararray.py
│   │           │   │   ├── _dtype_ctypes.py
│   │           │   │   ├── _dtype_ctypes.pyi
│   │           │   │   ├── _dtype.py
│   │           │   │   ├── _dtype.pyi
│   │           │   │   ├── einsumfunc.py
│   │           │   │   ├── fromnumeric.py
│   │           │   │   ├── function_base.py
│   │           │   │   ├── getlimits.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── _internal.py
│   │           │   │   ├── multiarray.py
│   │           │   │   ├── _multiarray_umath.py
│   │           │   │   ├── numeric.py
│   │           │   │   ├── numerictypes.py
│   │           │   │   ├── overrides.py
│   │           │   │   ├── overrides.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── arrayprint.cpython-314.pyc
│   │           │   │   │   ├── defchararray.cpython-314.pyc
│   │           │   │   │   ├── _dtype.cpython-314.pyc
│   │           │   │   │   ├── _dtype_ctypes.cpython-314.pyc
│   │           │   │   │   ├── einsumfunc.cpython-314.pyc
│   │           │   │   │   ├── fromnumeric.cpython-314.pyc
│   │           │   │   │   ├── function_base.cpython-314.pyc
│   │           │   │   │   ├── getlimits.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _internal.cpython-314.pyc
│   │           │   │   │   ├── multiarray.cpython-314.pyc
│   │           │   │   │   ├── _multiarray_umath.cpython-314.pyc
│   │           │   │   │   ├── numeric.cpython-314.pyc
│   │           │   │   │   ├── numerictypes.cpython-314.pyc
│   │           │   │   │   ├── overrides.cpython-314.pyc
│   │           │   │   │   ├── records.cpython-314.pyc
│   │           │   │   │   ├── shape_base.cpython-314.pyc
│   │           │   │   │   ├── umath.cpython-314.pyc
│   │           │   │   │   └── _utils.cpython-314.pyc
│   │           │   │   ├── records.py
│   │           │   │   ├── shape_base.py
│   │           │   │   ├── umath.py
│   │           │   │   └── _utils.py
│   │           │   ├── ctypeslib
│   │           │   │   ├── _ctypeslib.py
│   │           │   │   ├── _ctypeslib.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   └── __pycache__
│   │           │   │       ├── _ctypeslib.cpython-314.pyc
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── _distributor_init.py
│   │           │   ├── _distributor_init.pyi
│   │           │   ├── doc
│   │           │   │   ├── __pycache__
│   │           │   │   │   └── ufuncs.cpython-314.pyc
│   │           │   │   └── ufuncs.py
│   │           │   ├── dtypes.py
│   │           │   ├── dtypes.pyi
│   │           │   ├── exceptions.py
│   │           │   ├── exceptions.pyi
│   │           │   ├── _expired_attrs_2_0.py
│   │           │   ├── _expired_attrs_2_0.pyi
│   │           │   ├── f2py
│   │           │   │   ├── auxfuncs.py
│   │           │   │   ├── auxfuncs.pyi
│   │           │   │   ├── _backends
│   │           │   │   │   ├── _backend.py
│   │           │   │   │   ├── _backend.pyi
│   │           │   │   │   ├── _distutils.py
│   │           │   │   │   ├── _distutils.pyi
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __init__.pyi
│   │           │   │   │   ├── meson.build.template
│   │           │   │   │   ├── _meson.py
│   │           │   │   │   ├── _meson.pyi
│   │           │   │   │   └── __pycache__
│   │           │   │   │       ├── _backend.cpython-314.pyc
│   │           │   │   │       ├── _distutils.cpython-314.pyc
│   │           │   │   │       ├── __init__.cpython-314.pyc
│   │           │   │   │       └── _meson.cpython-314.pyc
│   │           │   │   ├── capi_maps.py
│   │           │   │   ├── capi_maps.pyi
│   │           │   │   ├── cb_rules.py
│   │           │   │   ├── cb_rules.pyi
│   │           │   │   ├── cfuncs.py
│   │           │   │   ├── cfuncs.pyi
│   │           │   │   ├── common_rules.py
│   │           │   │   ├── common_rules.pyi
│   │           │   │   ├── crackfortran.py
│   │           │   │   ├── crackfortran.pyi
│   │           │   │   ├── diagnose.py
│   │           │   │   ├── diagnose.pyi
│   │           │   │   ├── f2py2e.py
│   │           │   │   ├── f2py2e.pyi
│   │           │   │   ├── f90mod_rules.py
│   │           │   │   ├── f90mod_rules.pyi
│   │           │   │   ├── func2subr.py
│   │           │   │   ├── func2subr.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── _isocbind.py
│   │           │   │   ├── _isocbind.pyi
│   │           │   │   ├── __main__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── auxfuncs.cpython-314.pyc
│   │           │   │   │   ├── capi_maps.cpython-314.pyc
│   │           │   │   │   ├── cb_rules.cpython-314.pyc
│   │           │   │   │   ├── cfuncs.cpython-314.pyc
│   │           │   │   │   ├── common_rules.cpython-314.pyc
│   │           │   │   │   ├── crackfortran.cpython-314.pyc
│   │           │   │   │   ├── diagnose.cpython-314.pyc
│   │           │   │   │   ├── f2py2e.cpython-314.pyc
│   │           │   │   │   ├── f90mod_rules.cpython-314.pyc
│   │           │   │   │   ├── func2subr.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _isocbind.cpython-314.pyc
│   │           │   │   │   ├── __main__.cpython-314.pyc
│   │           │   │   │   ├── rules.cpython-314.pyc
│   │           │   │   │   ├── _src_pyf.cpython-314.pyc
│   │           │   │   │   ├── symbolic.cpython-314.pyc
│   │           │   │   │   ├── use_rules.cpython-314.pyc
│   │           │   │   │   └── __version__.cpython-314.pyc
│   │           │   │   ├── rules.py
│   │           │   │   ├── rules.pyi
│   │           │   │   ├── setup.cfg
│   │           │   │   ├── src
│   │           │   │   │   ├── fortranobject.c
│   │           │   │   │   └── fortranobject.h
│   │           │   │   ├── _src_pyf.py
│   │           │   │   ├── _src_pyf.pyi
│   │           │   │   ├── symbolic.py
│   │           │   │   ├── symbolic.pyi
│   │           │   │   ├── tests
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── test_abstract_interface.cpython-314.pyc
│   │           │   │   │   │   ├── test_array_from_pyobj.cpython-314.pyc
│   │           │   │   │   │   ├── test_assumed_shape.cpython-314.pyc
│   │           │   │   │   │   ├── test_block_docstring.cpython-314.pyc
│   │           │   │   │   │   ├── test_callback.cpython-314.pyc
│   │           │   │   │   │   ├── test_character.cpython-314.pyc
│   │           │   │   │   │   ├── test_common.cpython-314.pyc
│   │           │   │   │   │   ├── test_crackfortran.cpython-314.pyc
│   │           │   │   │   │   ├── test_data.cpython-314.pyc
│   │           │   │   │   │   ├── test_docs.cpython-314.pyc
│   │           │   │   │   │   ├── test_f2cmap.cpython-314.pyc
│   │           │   │   │   │   ├── test_f2py2e.cpython-314.pyc
│   │           │   │   │   │   ├── test_isoc.cpython-314.pyc
│   │           │   │   │   │   ├── test_kind.cpython-314.pyc
│   │           │   │   │   │   ├── test_mixed.cpython-314.pyc
│   │           │   │   │   │   ├── test_modules.cpython-314.pyc
│   │           │   │   │   │   ├── test_parameter.cpython-314.pyc
│   │           │   │   │   │   ├── test_pyf_src.cpython-314.pyc
│   │           │   │   │   │   ├── test_quoted_character.cpython-314.pyc
│   │           │   │   │   │   ├── test_regression.cpython-314.pyc
│   │           │   │   │   │   ├── test_return_character.cpython-314.pyc
│   │           │   │   │   │   ├── test_return_complex.cpython-314.pyc
│   │           │   │   │   │   ├── test_return_integer.cpython-314.pyc
│   │           │   │   │   │   ├── test_return_logical.cpython-314.pyc
│   │           │   │   │   │   ├── test_return_real.cpython-314.pyc
│   │           │   │   │   │   ├── test_routines.cpython-314.pyc
│   │           │   │   │   │   ├── test_semicolon_split.cpython-314.pyc
│   │           │   │   │   │   ├── test_size.cpython-314.pyc
│   │           │   │   │   │   ├── test_string.cpython-314.pyc
│   │           │   │   │   │   ├── test_symbolic.cpython-314.pyc
│   │           │   │   │   │   ├── test_value_attrspec.cpython-314.pyc
│   │           │   │   │   │   └── util.cpython-314.pyc
│   │           │   │   │   ├── src
│   │           │   │   │   │   ├── abstract_interface
│   │           │   │   │   │   │   ├── foo.f90
│   │           │   │   │   │   │   └── gh18403_mod.f90
│   │           │   │   │   │   ├── array_from_pyobj
│   │           │   │   │   │   │   └── wrapmodule.c
│   │           │   │   │   │   ├── assumed_shape
│   │           │   │   │   │   │   ├── .f2py_f2cmap
│   │           │   │   │   │   │   ├── foo_free.f90
│   │           │   │   │   │   │   ├── foo_mod.f90
│   │           │   │   │   │   │   ├── foo_use.f90
│   │           │   │   │   │   │   └── precision.f90
│   │           │   │   │   │   ├── block_docstring
│   │           │   │   │   │   │   └── foo.f
│   │           │   │   │   │   ├── callback
│   │           │   │   │   │   │   ├── foo.f
│   │           │   │   │   │   │   ├── gh17797.f90
│   │           │   │   │   │   │   ├── gh18335.f90
│   │           │   │   │   │   │   ├── gh25211.f
│   │           │   │   │   │   │   ├── gh25211.pyf
│   │           │   │   │   │   │   └── gh26681.f90
│   │           │   │   │   │   ├── cli
│   │           │   │   │   │   │   ├── gh_22819.pyf
│   │           │   │   │   │   │   ├── hi77.f
│   │           │   │   │   │   │   └── hiworld.f90
│   │           │   │   │   │   ├── common
│   │           │   │   │   │   │   ├── block.f
│   │           │   │   │   │   │   └── gh19161.f90
│   │           │   │   │   │   ├── crackfortran
│   │           │   │   │   │   │   ├── accesstype.f90
│   │           │   │   │   │   │   ├── common_with_division.f
│   │           │   │   │   │   │   ├── data_common.f
│   │           │   │   │   │   │   ├── data_multiplier.f
│   │           │   │   │   │   │   ├── data_stmts.f90
│   │           │   │   │   │   │   ├── data_with_comments.f
│   │           │   │   │   │   │   ├── foo_deps.f90
│   │           │   │   │   │   │   ├── gh15035.f
│   │           │   │   │   │   │   ├── gh17859.f
│   │           │   │   │   │   │   ├── gh22648.pyf
│   │           │   │   │   │   │   ├── gh23533.f
│   │           │   │   │   │   │   ├── gh23598.f90
│   │           │   │   │   │   │   ├── gh23598Warn.f90
│   │           │   │   │   │   │   ├── gh23879.f90
│   │           │   │   │   │   │   ├── gh27697.f90
│   │           │   │   │   │   │   ├── gh2848.f90
│   │           │   │   │   │   │   ├── operators.f90
│   │           │   │   │   │   │   ├── privatemod.f90
│   │           │   │   │   │   │   ├── publicmod.f90
│   │           │   │   │   │   │   ├── pubprivmod.f90
│   │           │   │   │   │   │   └── unicode_comment.f90
│   │           │   │   │   │   ├── f2cmap
│   │           │   │   │   │   │   ├── .f2py_f2cmap
│   │           │   │   │   │   │   └── isoFortranEnvMap.f90
│   │           │   │   │   │   ├── isocintrin
│   │           │   │   │   │   │   └── isoCtests.f90
│   │           │   │   │   │   ├── kind
│   │           │   │   │   │   │   └── foo.f90
│   │           │   │   │   │   ├── mixed
│   │           │   │   │   │   │   ├── foo.f
│   │           │   │   │   │   │   ├── foo_fixed.f90
│   │           │   │   │   │   │   └── foo_free.f90
│   │           │   │   │   │   ├── modules
│   │           │   │   │   │   │   ├── gh25337
│   │           │   │   │   │   │   │   ├── data.f90
│   │           │   │   │   │   │   │   └── use_data.f90
│   │           │   │   │   │   │   ├── gh26920
│   │           │   │   │   │   │   │   ├── two_mods_with_no_public_entities.f90
│   │           │   │   │   │   │   │   └── two_mods_with_one_public_routine.f90
│   │           │   │   │   │   │   ├── module_data_docstring.f90
│   │           │   │   │   │   │   └── use_modules.f90
│   │           │   │   │   │   ├── negative_bounds
│   │           │   │   │   │   │   └── issue_20853.f90
│   │           │   │   │   │   ├── parameter
│   │           │   │   │   │   │   ├── constant_array.f90
│   │           │   │   │   │   │   ├── constant_both.f90
│   │           │   │   │   │   │   ├── constant_compound.f90
│   │           │   │   │   │   │   ├── constant_integer.f90
│   │           │   │   │   │   │   ├── constant_non_compound.f90
│   │           │   │   │   │   │   └── constant_real.f90
│   │           │   │   │   │   ├── quoted_character
│   │           │   │   │   │   │   └── foo.f
│   │           │   │   │   │   ├── regression
│   │           │   │   │   │   │   ├── AB.inc
│   │           │   │   │   │   │   ├── assignOnlyModule.f90
│   │           │   │   │   │   │   ├── datonly.f90
│   │           │   │   │   │   │   ├── f77comments.f
│   │           │   │   │   │   │   ├── f77fixedform.f95
│   │           │   │   │   │   │   ├── f90continuation.f90
│   │           │   │   │   │   │   ├── incfile.f90
│   │           │   │   │   │   │   ├── inout.f90
│   │           │   │   │   │   │   ├── lower_f2py_fortran.f90
│   │           │   │   │   │   │   └── mod_derived_types.f90
│   │           │   │   │   │   ├── return_character
│   │           │   │   │   │   │   ├── foo77.f
│   │           │   │   │   │   │   └── foo90.f90
│   │           │   │   │   │   ├── return_complex
│   │           │   │   │   │   │   ├── foo77.f
│   │           │   │   │   │   │   └── foo90.f90
│   │           │   │   │   │   ├── return_integer
│   │           │   │   │   │   │   ├── foo77.f
│   │           │   │   │   │   │   └── foo90.f90
│   │           │   │   │   │   ├── return_logical
│   │           │   │   │   │   │   ├── foo77.f
│   │           │   │   │   │   │   └── foo90.f90
│   │           │   │   │   │   ├── return_real
│   │           │   │   │   │   │   ├── foo77.f
│   │           │   │   │   │   │   └── foo90.f90
│   │           │   │   │   │   ├── routines
│   │           │   │   │   │   │   ├── funcfortranname.f
│   │           │   │   │   │   │   ├── funcfortranname.pyf
│   │           │   │   │   │   │   ├── subrout.f
│   │           │   │   │   │   │   └── subrout.pyf
│   │           │   │   │   │   ├── size
│   │           │   │   │   │   │   └── foo.f90
│   │           │   │   │   │   ├── string
│   │           │   │   │   │   │   ├── char.f90
│   │           │   │   │   │   │   ├── fixed_string.f90
│   │           │   │   │   │   │   ├── gh24008.f
│   │           │   │   │   │   │   ├── gh24662.f90
│   │           │   │   │   │   │   ├── gh25286_bc.pyf
│   │           │   │   │   │   │   ├── gh25286.f90
│   │           │   │   │   │   │   ├── gh25286.pyf
│   │           │   │   │   │   │   ├── scalar_string.f90
│   │           │   │   │   │   │   └── string.f
│   │           │   │   │   │   └── value_attrspec
│   │           │   │   │   │       └── gh21665.f90
│   │           │   │   │   ├── test_abstract_interface.py
│   │           │   │   │   ├── test_array_from_pyobj.py
│   │           │   │   │   ├── test_assumed_shape.py
│   │           │   │   │   ├── test_block_docstring.py
│   │           │   │   │   ├── test_callback.py
│   │           │   │   │   ├── test_character.py
│   │           │   │   │   ├── test_common.py
│   │           │   │   │   ├── test_crackfortran.py
│   │           │   │   │   ├── test_data.py
│   │           │   │   │   ├── test_docs.py
│   │           │   │   │   ├── test_f2cmap.py
│   │           │   │   │   ├── test_f2py2e.py
│   │           │   │   │   ├── test_isoc.py
│   │           │   │   │   ├── test_kind.py
│   │           │   │   │   ├── test_mixed.py
│   │           │   │   │   ├── test_modules.py
│   │           │   │   │   ├── test_parameter.py
│   │           │   │   │   ├── test_pyf_src.py
│   │           │   │   │   ├── test_quoted_character.py
│   │           │   │   │   ├── test_regression.py
│   │           │   │   │   ├── test_return_character.py
│   │           │   │   │   ├── test_return_complex.py
│   │           │   │   │   ├── test_return_integer.py
│   │           │   │   │   ├── test_return_logical.py
│   │           │   │   │   ├── test_return_real.py
│   │           │   │   │   ├── test_routines.py
│   │           │   │   │   ├── test_semicolon_split.py
│   │           │   │   │   ├── test_size.py
│   │           │   │   │   ├── test_string.py
│   │           │   │   │   ├── test_symbolic.py
│   │           │   │   │   ├── test_value_attrspec.py
│   │           │   │   │   └── util.py
│   │           │   │   ├── use_rules.py
│   │           │   │   ├── use_rules.pyi
│   │           │   │   ├── __version__.py
│   │           │   │   └── __version__.pyi
│   │           │   ├── fft
│   │           │   │   ├── _helper.py
│   │           │   │   ├── _helper.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── _pocketfft.py
│   │           │   │   ├── _pocketfft.pyi
│   │           │   │   ├── _pocketfft_umath.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _helper.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── _pocketfft.cpython-314.pyc
│   │           │   │   └── tests
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   ├── test_helper.cpython-314.pyc
│   │           │   │       │   └── test_pocketfft.cpython-314.pyc
│   │           │   │       ├── test_helper.py
│   │           │   │       └── test_pocketfft.py
│   │           │   ├── _globals.py
│   │           │   ├── _globals.pyi
│   │           │   ├── __init__.cython-30.pxd
│   │           │   ├── __init__.pxd
│   │           │   ├── __init__.py
│   │           │   ├── __init__.pyi
│   │           │   ├── lib
│   │           │   │   ├── _arraypad_impl.py
│   │           │   │   ├── _arraypad_impl.pyi
│   │           │   │   ├── _arraysetops_impl.py
│   │           │   │   ├── _arraysetops_impl.pyi
│   │           │   │   ├── _arrayterator_impl.py
│   │           │   │   ├── _arrayterator_impl.pyi
│   │           │   │   ├── _array_utils_impl.py
│   │           │   │   ├── _array_utils_impl.pyi
│   │           │   │   ├── array_utils.py
│   │           │   │   ├── array_utils.pyi
│   │           │   │   ├── _datasource.py
│   │           │   │   ├── _datasource.pyi
│   │           │   │   ├── _format_impl.py
│   │           │   │   ├── _format_impl.pyi
│   │           │   │   ├── format.py
│   │           │   │   ├── format.pyi
│   │           │   │   ├── _function_base_impl.py
│   │           │   │   ├── _function_base_impl.pyi
│   │           │   │   ├── _histograms_impl.py
│   │           │   │   ├── _histograms_impl.pyi
│   │           │   │   ├── _index_tricks_impl.py
│   │           │   │   ├── _index_tricks_impl.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── introspect.py
│   │           │   │   ├── introspect.pyi
│   │           │   │   ├── _iotools.py
│   │           │   │   ├── _iotools.pyi
│   │           │   │   ├── mixins.py
│   │           │   │   ├── mixins.pyi
│   │           │   │   ├── _nanfunctions_impl.py
│   │           │   │   ├── _nanfunctions_impl.pyi
│   │           │   │   ├── _npyio_impl.py
│   │           │   │   ├── _npyio_impl.pyi
│   │           │   │   ├── npyio.py
│   │           │   │   ├── npyio.pyi
│   │           │   │   ├── _polynomial_impl.py
│   │           │   │   ├── _polynomial_impl.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _arraypad_impl.cpython-314.pyc
│   │           │   │   │   ├── _arraysetops_impl.cpython-314.pyc
│   │           │   │   │   ├── _arrayterator_impl.cpython-314.pyc
│   │           │   │   │   ├── array_utils.cpython-314.pyc
│   │           │   │   │   ├── _array_utils_impl.cpython-314.pyc
│   │           │   │   │   ├── _datasource.cpython-314.pyc
│   │           │   │   │   ├── format.cpython-314.pyc
│   │           │   │   │   ├── _format_impl.cpython-314.pyc
│   │           │   │   │   ├── _function_base_impl.cpython-314.pyc
│   │           │   │   │   ├── _histograms_impl.cpython-314.pyc
│   │           │   │   │   ├── _index_tricks_impl.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── introspect.cpython-314.pyc
│   │           │   │   │   ├── _iotools.cpython-314.pyc
│   │           │   │   │   ├── mixins.cpython-314.pyc
│   │           │   │   │   ├── _nanfunctions_impl.cpython-314.pyc
│   │           │   │   │   ├── npyio.cpython-314.pyc
│   │           │   │   │   ├── _npyio_impl.cpython-314.pyc
│   │           │   │   │   ├── _polynomial_impl.cpython-314.pyc
│   │           │   │   │   ├── recfunctions.cpython-314.pyc
│   │           │   │   │   ├── scimath.cpython-314.pyc
│   │           │   │   │   ├── _scimath_impl.cpython-314.pyc
│   │           │   │   │   ├── _shape_base_impl.cpython-314.pyc
│   │           │   │   │   ├── stride_tricks.cpython-314.pyc
│   │           │   │   │   ├── _stride_tricks_impl.cpython-314.pyc
│   │           │   │   │   ├── _twodim_base_impl.cpython-314.pyc
│   │           │   │   │   ├── _type_check_impl.cpython-314.pyc
│   │           │   │   │   ├── _ufunclike_impl.cpython-314.pyc
│   │           │   │   │   ├── user_array.cpython-314.pyc
│   │           │   │   │   ├── _user_array_impl.cpython-314.pyc
│   │           │   │   │   ├── _utils_impl.cpython-314.pyc
│   │           │   │   │   └── _version.cpython-314.pyc
│   │           │   │   ├── recfunctions.py
│   │           │   │   ├── recfunctions.pyi
│   │           │   │   ├── _scimath_impl.py
│   │           │   │   ├── _scimath_impl.pyi
│   │           │   │   ├── scimath.py
│   │           │   │   ├── scimath.pyi
│   │           │   │   ├── _shape_base_impl.py
│   │           │   │   ├── _shape_base_impl.pyi
│   │           │   │   ├── _stride_tricks_impl.py
│   │           │   │   ├── _stride_tricks_impl.pyi
│   │           │   │   ├── stride_tricks.py
│   │           │   │   ├── stride_tricks.pyi
│   │           │   │   ├── tests
│   │           │   │   │   ├── data
│   │           │   │   │   │   ├── py2-np0-objarr.npy
│   │           │   │   │   │   ├── py2-objarr.npy
│   │           │   │   │   │   ├── py2-objarr.npz
│   │           │   │   │   │   ├── py3-objarr.npy
│   │           │   │   │   │   ├── py3-objarr.npz
│   │           │   │   │   │   ├── python3.npy
│   │           │   │   │   │   └── win64python2.npy
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── test_arraypad.cpython-314.pyc
│   │           │   │   │   │   ├── test_arraysetops.cpython-314.pyc
│   │           │   │   │   │   ├── test_arrayterator.cpython-314.pyc
│   │           │   │   │   │   ├── test_array_utils.cpython-314.pyc
│   │           │   │   │   │   ├── test__datasource.cpython-314.pyc
│   │           │   │   │   │   ├── test_format.cpython-314.pyc
│   │           │   │   │   │   ├── test_function_base.cpython-314.pyc
│   │           │   │   │   │   ├── test_histograms.cpython-314.pyc
│   │           │   │   │   │   ├── test_index_tricks.cpython-314.pyc
│   │           │   │   │   │   ├── test_io.cpython-314.pyc
│   │           │   │   │   │   ├── test__iotools.cpython-314.pyc
│   │           │   │   │   │   ├── test_loadtxt.cpython-314.pyc
│   │           │   │   │   │   ├── test_mixins.cpython-314.pyc
│   │           │   │   │   │   ├── test_nanfunctions.cpython-314.pyc
│   │           │   │   │   │   ├── test_packbits.cpython-314.pyc
│   │           │   │   │   │   ├── test_polynomial.cpython-314.pyc
│   │           │   │   │   │   ├── test_recfunctions.cpython-314.pyc
│   │           │   │   │   │   ├── test_regression.cpython-314.pyc
│   │           │   │   │   │   ├── test_shape_base.cpython-314.pyc
│   │           │   │   │   │   ├── test_stride_tricks.cpython-314.pyc
│   │           │   │   │   │   ├── test_twodim_base.cpython-314.pyc
│   │           │   │   │   │   ├── test_type_check.cpython-314.pyc
│   │           │   │   │   │   ├── test_ufunclike.cpython-314.pyc
│   │           │   │   │   │   ├── test_utils.cpython-314.pyc
│   │           │   │   │   │   └── test__version.cpython-314.pyc
│   │           │   │   │   ├── test_arraypad.py
│   │           │   │   │   ├── test_arraysetops.py
│   │           │   │   │   ├── test_arrayterator.py
│   │           │   │   │   ├── test_array_utils.py
│   │           │   │   │   ├── test__datasource.py
│   │           │   │   │   ├── test_format.py
│   │           │   │   │   ├── test_function_base.py
│   │           │   │   │   ├── test_histograms.py
│   │           │   │   │   ├── test_index_tricks.py
│   │           │   │   │   ├── test_io.py
│   │           │   │   │   ├── test__iotools.py
│   │           │   │   │   ├── test_loadtxt.py
│   │           │   │   │   ├── test_mixins.py
│   │           │   │   │   ├── test_nanfunctions.py
│   │           │   │   │   ├── test_packbits.py
│   │           │   │   │   ├── test_polynomial.py
│   │           │   │   │   ├── test_recfunctions.py
│   │           │   │   │   ├── test_regression.py
│   │           │   │   │   ├── test_shape_base.py
│   │           │   │   │   ├── test_stride_tricks.py
│   │           │   │   │   ├── test_twodim_base.py
│   │           │   │   │   ├── test_type_check.py
│   │           │   │   │   ├── test_ufunclike.py
│   │           │   │   │   ├── test_utils.py
│   │           │   │   │   └── test__version.py
│   │           │   │   ├── _twodim_base_impl.py
│   │           │   │   ├── _twodim_base_impl.pyi
│   │           │   │   ├── _type_check_impl.py
│   │           │   │   ├── _type_check_impl.pyi
│   │           │   │   ├── _ufunclike_impl.py
│   │           │   │   ├── _ufunclike_impl.pyi
│   │           │   │   ├── _user_array_impl.py
│   │           │   │   ├── _user_array_impl.pyi
│   │           │   │   ├── user_array.py
│   │           │   │   ├── user_array.pyi
│   │           │   │   ├── _utils_impl.py
│   │           │   │   ├── _utils_impl.pyi
│   │           │   │   ├── _version.py
│   │           │   │   └── _version.pyi
│   │           │   ├── linalg
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── lapack_lite.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── lapack_lite.pyi
│   │           │   │   ├── _linalg.py
│   │           │   │   ├── _linalg.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── _linalg.cpython-314.pyc
│   │           │   │   ├── tests
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── test_deprecations.cpython-314.pyc
│   │           │   │   │   │   ├── test_linalg.cpython-314.pyc
│   │           │   │   │   │   └── test_regression.cpython-314.pyc
│   │           │   │   │   ├── test_deprecations.py
│   │           │   │   │   ├── test_linalg.py
│   │           │   │   │   └── test_regression.py
│   │           │   │   ├── _umath_linalg.cpython-314-x86_64-linux-gnu.so
│   │           │   │   └── _umath_linalg.pyi
│   │           │   ├── ma
│   │           │   │   ├── API_CHANGES.txt
│   │           │   │   ├── core.py
│   │           │   │   ├── core.pyi
│   │           │   │   ├── extras.py
│   │           │   │   ├── extras.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── LICENSE
│   │           │   │   ├── mrecords.py
│   │           │   │   ├── mrecords.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── core.cpython-314.pyc
│   │           │   │   │   ├── extras.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── mrecords.cpython-314.pyc
│   │           │   │   │   └── testutils.cpython-314.pyc
│   │           │   │   ├── README.rst
│   │           │   │   ├── tests
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── test_arrayobject.cpython-314.pyc
│   │           │   │   │   │   ├── test_core.cpython-314.pyc
│   │           │   │   │   │   ├── test_deprecations.cpython-314.pyc
│   │           │   │   │   │   ├── test_extras.cpython-314.pyc
│   │           │   │   │   │   ├── test_mrecords.cpython-314.pyc
│   │           │   │   │   │   ├── test_old_ma.cpython-314.pyc
│   │           │   │   │   │   ├── test_regression.cpython-314.pyc
│   │           │   │   │   │   └── test_subclassing.cpython-314.pyc
│   │           │   │   │   ├── test_arrayobject.py
│   │           │   │   │   ├── test_core.py
│   │           │   │   │   ├── test_deprecations.py
│   │           │   │   │   ├── test_extras.py
│   │           │   │   │   ├── test_mrecords.py
│   │           │   │   │   ├── test_old_ma.py
│   │           │   │   │   ├── test_regression.py
│   │           │   │   │   └── test_subclassing.py
│   │           │   │   ├── testutils.py
│   │           │   │   └── testutils.pyi
│   │           │   ├── matlib.py
│   │           │   ├── matlib.pyi
│   │           │   ├── matrixlib
│   │           │   │   ├── defmatrix.py
│   │           │   │   ├── defmatrix.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── defmatrix.cpython-314.pyc
│   │           │   │   │   └── __init__.cpython-314.pyc
│   │           │   │   └── tests
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   ├── test_defmatrix.cpython-314.pyc
│   │           │   │       │   ├── test_interaction.cpython-314.pyc
│   │           │   │       │   ├── test_masked_matrix.cpython-314.pyc
│   │           │   │       │   ├── test_matrix_linalg.cpython-314.pyc
│   │           │   │       │   ├── test_multiarray.cpython-314.pyc
│   │           │   │       │   ├── test_numeric.cpython-314.pyc
│   │           │   │       │   └── test_regression.cpython-314.pyc
│   │           │   │       ├── test_defmatrix.py
│   │           │   │       ├── test_interaction.py
│   │           │   │       ├── test_masked_matrix.py
│   │           │   │       ├── test_matrix_linalg.py
│   │           │   │       ├── test_multiarray.py
│   │           │   │       ├── test_numeric.py
│   │           │   │       └── test_regression.py
│   │           │   ├── polynomial
│   │           │   │   ├── chebyshev.py
│   │           │   │   ├── chebyshev.pyi
│   │           │   │   ├── hermite_e.py
│   │           │   │   ├── hermite_e.pyi
│   │           │   │   ├── hermite.py
│   │           │   │   ├── hermite.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── laguerre.py
│   │           │   │   ├── laguerre.pyi
│   │           │   │   ├── legendre.py
│   │           │   │   ├── legendre.pyi
│   │           │   │   ├── _polybase.py
│   │           │   │   ├── _polybase.pyi
│   │           │   │   ├── polynomial.py
│   │           │   │   ├── polynomial.pyi
│   │           │   │   ├── _polytypes.pyi
│   │           │   │   ├── polyutils.py
│   │           │   │   ├── polyutils.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── chebyshev.cpython-314.pyc
│   │           │   │   │   ├── hermite.cpython-314.pyc
│   │           │   │   │   ├── hermite_e.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── laguerre.cpython-314.pyc
│   │           │   │   │   ├── legendre.cpython-314.pyc
│   │           │   │   │   ├── _polybase.cpython-314.pyc
│   │           │   │   │   ├── polynomial.cpython-314.pyc
│   │           │   │   │   └── polyutils.cpython-314.pyc
│   │           │   │   └── tests
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   ├── test_chebyshev.cpython-314.pyc
│   │           │   │       │   ├── test_classes.cpython-314.pyc
│   │           │   │       │   ├── test_hermite.cpython-314.pyc
│   │           │   │       │   ├── test_hermite_e.cpython-314.pyc
│   │           │   │       │   ├── test_laguerre.cpython-314.pyc
│   │           │   │       │   ├── test_legendre.cpython-314.pyc
│   │           │   │       │   ├── test_polynomial.cpython-314.pyc
│   │           │   │       │   ├── test_polyutils.cpython-314.pyc
│   │           │   │       │   ├── test_printing.cpython-314.pyc
│   │           │   │       │   └── test_symbol.cpython-314.pyc
│   │           │   │       ├── test_chebyshev.py
│   │           │   │       ├── test_classes.py
│   │           │   │       ├── test_hermite_e.py
│   │           │   │       ├── test_hermite.py
│   │           │   │       ├── test_laguerre.py
│   │           │   │       ├── test_legendre.py
│   │           │   │       ├── test_polynomial.py
│   │           │   │       ├── test_polyutils.py
│   │           │   │       ├── test_printing.py
│   │           │   │       └── test_symbol.py
│   │           │   ├── __pycache__
│   │           │   │   ├── _array_api_info.cpython-314.pyc
│   │           │   │   ├── __config__.cpython-314.pyc
│   │           │   │   ├── _configtool.cpython-314.pyc
│   │           │   │   ├── conftest.cpython-314.pyc
│   │           │   │   ├── _distributor_init.cpython-314.pyc
│   │           │   │   ├── dtypes.cpython-314.pyc
│   │           │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   ├── _expired_attrs_2_0.cpython-314.pyc
│   │           │   │   ├── _globals.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── matlib.cpython-314.pyc
│   │           │   │   ├── _pytesttester.cpython-314.pyc
│   │           │   │   └── version.cpython-314.pyc
│   │           │   ├── _pyinstaller
│   │           │   │   ├── hook-numpy.py
│   │           │   │   ├── hook-numpy.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── hook-numpy.cpython-314.pyc
│   │           │   │   │   └── __init__.cpython-314.pyc
│   │           │   │   └── tests
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   ├── pyinstaller-smoke.cpython-314.pyc
│   │           │   │       │   └── test_pyinstaller.cpython-314.pyc
│   │           │   │       ├── pyinstaller-smoke.py
│   │           │   │       └── test_pyinstaller.py
│   │           │   ├── _pytesttester.py
│   │           │   ├── _pytesttester.pyi
│   │           │   ├── py.typed
│   │           │   ├── random
│   │           │   │   ├── bit_generator.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── bit_generator.pxd
│   │           │   │   ├── bit_generator.pyi
│   │           │   │   ├── _bounded_integers.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _bounded_integers.pxd
│   │           │   │   ├── _bounded_integers.pyi
│   │           │   │   ├── c_distributions.pxd
│   │           │   │   ├── _common.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _common.pxd
│   │           │   │   ├── _common.pyi
│   │           │   │   ├── _examples
│   │           │   │   │   ├── cffi
│   │           │   │   │   │   ├── extending.py
│   │           │   │   │   │   ├── parse.py
│   │           │   │   │   │   └── __pycache__
│   │           │   │   │   │       ├── extending.cpython-314.pyc
│   │           │   │   │   │       └── parse.cpython-314.pyc
│   │           │   │   │   ├── cython
│   │           │   │   │   │   ├── extending_distributions.pyx
│   │           │   │   │   │   ├── extending.pyx
│   │           │   │   │   │   └── meson.build
│   │           │   │   │   └── numba
│   │           │   │   │       ├── extending_distributions.py
│   │           │   │   │       ├── extending.py
│   │           │   │   │       └── __pycache__
│   │           │   │   │           ├── extending.cpython-314.pyc
│   │           │   │   │           └── extending_distributions.cpython-314.pyc
│   │           │   │   ├── _generator.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _generator.pyi
│   │           │   │   ├── __init__.pxd
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── lib
│   │           │   │   │   └── libnpyrandom.a
│   │           │   │   ├── LICENSE.md
│   │           │   │   ├── _mt19937.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _mt19937.pyi
│   │           │   │   ├── mtrand.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── mtrand.pyi
│   │           │   │   ├── _pcg64.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _pcg64.pyi
│   │           │   │   ├── _philox.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _philox.pyi
│   │           │   │   ├── _pickle.py
│   │           │   │   ├── _pickle.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── _pickle.cpython-314.pyc
│   │           │   │   ├── _sfc64.cpython-314-x86_64-linux-gnu.so
│   │           │   │   ├── _sfc64.pyi
│   │           │   │   └── tests
│   │           │   │       ├── data
│   │           │   │       │   ├── generator_pcg64_np121.pkl.gz
│   │           │   │       │   ├── generator_pcg64_np126.pkl.gz
│   │           │   │       │   ├── __init__.py
│   │           │   │       │   ├── mt19937-testset-1.csv
│   │           │   │       │   ├── mt19937-testset-2.csv
│   │           │   │       │   ├── pcg64dxsm-testset-1.csv
│   │           │   │       │   ├── pcg64dxsm-testset-2.csv
│   │           │   │       │   ├── pcg64-testset-1.csv
│   │           │   │       │   ├── pcg64-testset-2.csv
│   │           │   │       │   ├── philox-testset-1.csv
│   │           │   │       │   ├── philox-testset-2.csv
│   │           │   │       │   ├── __pycache__
│   │           │   │       │   │   └── __init__.cpython-314.pyc
│   │           │   │       │   ├── sfc64_np126.pkl.gz
│   │           │   │       │   ├── sfc64-testset-1.csv
│   │           │   │       │   └── sfc64-testset-2.csv
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   ├── test_direct.cpython-314.pyc
│   │           │   │       │   ├── test_extending.cpython-314.pyc
│   │           │   │       │   ├── test_generator_mt19937.cpython-314.pyc
│   │           │   │       │   ├── test_generator_mt19937_regressions.cpython-314.pyc
│   │           │   │       │   ├── test_random.cpython-314.pyc
│   │           │   │       │   ├── test_randomstate.cpython-314.pyc
│   │           │   │       │   ├── test_randomstate_regression.cpython-314.pyc
│   │           │   │       │   ├── test_regression.cpython-314.pyc
│   │           │   │       │   ├── test_seed_sequence.cpython-314.pyc
│   │           │   │       │   └── test_smoke.cpython-314.pyc
│   │           │   │       ├── test_direct.py
│   │           │   │       ├── test_extending.py
│   │           │   │       ├── test_generator_mt19937.py
│   │           │   │       ├── test_generator_mt19937_regressions.py
│   │           │   │       ├── test_random.py
│   │           │   │       ├── test_randomstate.py
│   │           │   │       ├── test_randomstate_regression.py
│   │           │   │       ├── test_regression.py
│   │           │   │       ├── test_seed_sequence.py
│   │           │   │       └── test_smoke.py
│   │           │   ├── rec
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   └── __pycache__
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── strings
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   └── __pycache__
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── testing
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── overrides.py
│   │           │   │   ├── overrides.pyi
│   │           │   │   ├── print_coercion_tables.py
│   │           │   │   ├── print_coercion_tables.pyi
│   │           │   │   ├── _private
│   │           │   │   │   ├── extbuild.py
│   │           │   │   │   ├── extbuild.pyi
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __init__.pyi
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── extbuild.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   └── utils.cpython-314.pyc
│   │           │   │   │   ├── utils.py
│   │           │   │   │   └── utils.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── overrides.cpython-314.pyc
│   │           │   │   │   └── print_coercion_tables.cpython-314.pyc
│   │           │   │   └── tests
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   └── test_utils.cpython-314.pyc
│   │           │   │       └── test_utils.py
│   │           │   ├── tests
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── test__all__.cpython-314.pyc
│   │           │   │   │   ├── test_configtool.cpython-314.pyc
│   │           │   │   │   ├── test_ctypeslib.cpython-314.pyc
│   │           │   │   │   ├── test_lazyloading.cpython-314.pyc
│   │           │   │   │   ├── test_matlib.cpython-314.pyc
│   │           │   │   │   ├── test_numpy_config.cpython-314.pyc
│   │           │   │   │   ├── test_numpy_version.cpython-314.pyc
│   │           │   │   │   ├── test_public_api.cpython-314.pyc
│   │           │   │   │   ├── test_reloading.cpython-314.pyc
│   │           │   │   │   ├── test_scripts.cpython-314.pyc
│   │           │   │   │   └── test_warnings.cpython-314.pyc
│   │           │   │   ├── test__all__.py
│   │           │   │   ├── test_configtool.py
│   │           │   │   ├── test_ctypeslib.py
│   │           │   │   ├── test_lazyloading.py
│   │           │   │   ├── test_matlib.py
│   │           │   │   ├── test_numpy_config.py
│   │           │   │   ├── test_numpy_version.py
│   │           │   │   ├── test_public_api.py
│   │           │   │   ├── test_reloading.py
│   │           │   │   ├── test_scripts.py
│   │           │   │   └── test_warnings.py
│   │           │   ├── _typing
│   │           │   │   ├── _add_docstring.py
│   │           │   │   ├── _array_like.py
│   │           │   │   ├── _char_codes.py
│   │           │   │   ├── _dtype_like.py
│   │           │   │   ├── _extended_precision.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── _nbit_base.py
│   │           │   │   ├── _nbit_base.pyi
│   │           │   │   ├── _nbit.py
│   │           │   │   ├── _nested_sequence.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _add_docstring.cpython-314.pyc
│   │           │   │   │   ├── _array_like.cpython-314.pyc
│   │           │   │   │   ├── _char_codes.cpython-314.pyc
│   │           │   │   │   ├── _dtype_like.cpython-314.pyc
│   │           │   │   │   ├── _extended_precision.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _nbit_base.cpython-314.pyc
│   │           │   │   │   ├── _nbit.cpython-314.pyc
│   │           │   │   │   ├── _nested_sequence.cpython-314.pyc
│   │           │   │   │   ├── _scalars.cpython-314.pyc
│   │           │   │   │   ├── _shape.cpython-314.pyc
│   │           │   │   │   └── _ufunc.cpython-314.pyc
│   │           │   │   ├── _scalars.py
│   │           │   │   ├── _shape.py
│   │           │   │   ├── _ufunc.py
│   │           │   │   └── _ufunc.pyi
│   │           │   ├── typing
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── mypy_plugin.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── mypy_plugin.cpython-314.pyc
│   │           │   │   └── tests
│   │           │   │       ├── data
│   │           │   │       │   ├── fail
│   │           │   │       │   │   ├── arithmetic.pyi
│   │           │   │       │   │   ├── array_constructors.pyi
│   │           │   │       │   │   ├── array_like.pyi
│   │           │   │       │   │   ├── array_pad.pyi
│   │           │   │       │   │   ├── arrayprint.pyi
│   │           │   │       │   │   ├── arrayterator.pyi
│   │           │   │       │   │   ├── bitwise_ops.pyi
│   │           │   │       │   │   ├── chararray.pyi
│   │           │   │       │   │   ├── char.pyi
│   │           │   │       │   │   ├── comparisons.pyi
│   │           │   │       │   │   ├── constants.pyi
│   │           │   │       │   │   ├── datasource.pyi
│   │           │   │       │   │   ├── dtype.pyi
│   │           │   │       │   │   ├── einsumfunc.pyi
│   │           │   │       │   │   ├── flatiter.pyi
│   │           │   │       │   │   ├── fromnumeric.pyi
│   │           │   │       │   │   ├── histograms.pyi
│   │           │   │       │   │   ├── index_tricks.pyi
│   │           │   │       │   │   ├── lib_function_base.pyi
│   │           │   │       │   │   ├── lib_polynomial.pyi
│   │           │   │       │   │   ├── lib_utils.pyi
│   │           │   │       │   │   ├── lib_version.pyi
│   │           │   │       │   │   ├── linalg.pyi
│   │           │   │       │   │   ├── ma.pyi
│   │           │   │       │   │   ├── memmap.pyi
│   │           │   │       │   │   ├── modules.pyi
│   │           │   │       │   │   ├── multiarray.pyi
│   │           │   │       │   │   ├── ndarray_misc.pyi
│   │           │   │       │   │   ├── ndarray.pyi
│   │           │   │       │   │   ├── nditer.pyi
│   │           │   │       │   │   ├── nested_sequence.pyi
│   │           │   │       │   │   ├── npyio.pyi
│   │           │   │       │   │   ├── numerictypes.pyi
│   │           │   │       │   │   ├── random.pyi
│   │           │   │       │   │   ├── rec.pyi
│   │           │   │       │   │   ├── scalars.pyi
│   │           │   │       │   │   ├── shape_base.pyi
│   │           │   │       │   │   ├── shape.pyi
│   │           │   │       │   │   ├── stride_tricks.pyi
│   │           │   │       │   │   ├── strings.pyi
│   │           │   │       │   │   ├── testing.pyi
│   │           │   │       │   │   ├── twodim_base.pyi
│   │           │   │       │   │   ├── type_check.pyi
│   │           │   │       │   │   ├── ufunc_config.pyi
│   │           │   │       │   │   ├── ufunclike.pyi
│   │           │   │       │   │   ├── ufuncs.pyi
│   │           │   │       │   │   └── warnings_and_errors.pyi
│   │           │   │       │   ├── misc
│   │           │   │       │   │   └── extended_precision.pyi
│   │           │   │       │   ├── mypy.ini
│   │           │   │       │   ├── pass
│   │           │   │       │   │   ├── arithmetic.py
│   │           │   │       │   │   ├── array_constructors.py
│   │           │   │       │   │   ├── array_like.py
│   │           │   │       │   │   ├── arrayprint.py
│   │           │   │       │   │   ├── arrayterator.py
│   │           │   │       │   │   ├── bitwise_ops.py
│   │           │   │       │   │   ├── comparisons.py
│   │           │   │       │   │   ├── dtype.py
│   │           │   │       │   │   ├── einsumfunc.py
│   │           │   │       │   │   ├── flatiter.py
│   │           │   │       │   │   ├── fromnumeric.py
│   │           │   │       │   │   ├── index_tricks.py
│   │           │   │       │   │   ├── lib_user_array.py
│   │           │   │       │   │   ├── lib_utils.py
│   │           │   │       │   │   ├── lib_version.py
│   │           │   │       │   │   ├── literal.py
│   │           │   │       │   │   ├── ma.py
│   │           │   │       │   │   ├── mod.py
│   │           │   │       │   │   ├── modules.py
│   │           │   │       │   │   ├── multiarray.py
│   │           │   │       │   │   ├── ndarray_conversion.py
│   │           │   │       │   │   ├── ndarray_misc.py
│   │           │   │       │   │   ├── ndarray_shape_manipulation.py
│   │           │   │       │   │   ├── nditer.py
│   │           │   │       │   │   ├── numeric.py
│   │           │   │       │   │   ├── numerictypes.py
│   │           │   │       │   │   ├── __pycache__
│   │           │   │       │   │   │   ├── arithmetic.cpython-314.pyc
│   │           │   │       │   │   │   ├── array_constructors.cpython-314.pyc
│   │           │   │       │   │   │   ├── array_like.cpython-314.pyc
│   │           │   │       │   │   │   ├── arrayprint.cpython-314.pyc
│   │           │   │       │   │   │   ├── arrayterator.cpython-314.pyc
│   │           │   │       │   │   │   ├── bitwise_ops.cpython-314.pyc
│   │           │   │       │   │   │   ├── comparisons.cpython-314.pyc
│   │           │   │       │   │   │   ├── dtype.cpython-314.pyc
│   │           │   │       │   │   │   ├── einsumfunc.cpython-314.pyc
│   │           │   │       │   │   │   ├── flatiter.cpython-314.pyc
│   │           │   │       │   │   │   ├── fromnumeric.cpython-314.pyc
│   │           │   │       │   │   │   ├── index_tricks.cpython-314.pyc
│   │           │   │       │   │   │   ├── lib_user_array.cpython-314.pyc
│   │           │   │       │   │   │   ├── lib_utils.cpython-314.pyc
│   │           │   │       │   │   │   ├── lib_version.cpython-314.pyc
│   │           │   │       │   │   │   ├── literal.cpython-314.pyc
│   │           │   │       │   │   │   ├── ma.cpython-314.pyc
│   │           │   │       │   │   │   ├── mod.cpython-314.pyc
│   │           │   │       │   │   │   ├── modules.cpython-314.pyc
│   │           │   │       │   │   │   ├── multiarray.cpython-314.pyc
│   │           │   │       │   │   │   ├── ndarray_conversion.cpython-314.pyc
│   │           │   │       │   │   │   ├── ndarray_misc.cpython-314.pyc
│   │           │   │       │   │   │   ├── ndarray_shape_manipulation.cpython-314.pyc
│   │           │   │       │   │   │   ├── nditer.cpython-314.pyc
│   │           │   │       │   │   │   ├── numeric.cpython-314.pyc
│   │           │   │       │   │   │   ├── numerictypes.cpython-314.pyc
│   │           │   │       │   │   │   ├── random.cpython-314.pyc
│   │           │   │       │   │   │   ├── recfunctions.cpython-314.pyc
│   │           │   │       │   │   │   ├── scalars.cpython-314.pyc
│   │           │   │       │   │   │   ├── shape.cpython-314.pyc
│   │           │   │       │   │   │   ├── simple.cpython-314.pyc
│   │           │   │       │   │   │   ├── ufunc_config.cpython-314.pyc
│   │           │   │       │   │   │   ├── ufunclike.cpython-314.pyc
│   │           │   │       │   │   │   ├── ufuncs.cpython-314.pyc
│   │           │   │       │   │   │   └── warnings_and_errors.cpython-314.pyc
│   │           │   │       │   │   ├── random.py
│   │           │   │       │   │   ├── recfunctions.py
│   │           │   │       │   │   ├── scalars.py
│   │           │   │       │   │   ├── shape.py
│   │           │   │       │   │   ├── simple.py
│   │           │   │       │   │   ├── ufunc_config.py
│   │           │   │       │   │   ├── ufunclike.py
│   │           │   │       │   │   ├── ufuncs.py
│   │           │   │       │   │   └── warnings_and_errors.py
│   │           │   │       │   └── reveal
│   │           │   │       │       ├── arithmetic.pyi
│   │           │   │       │       ├── array_api_info.pyi
│   │           │   │       │       ├── array_constructors.pyi
│   │           │   │       │       ├── arraypad.pyi
│   │           │   │       │       ├── arrayprint.pyi
│   │           │   │       │       ├── arraysetops.pyi
│   │           │   │       │       ├── arrayterator.pyi
│   │           │   │       │       ├── bitwise_ops.pyi
│   │           │   │       │       ├── chararray.pyi
│   │           │   │       │       ├── char.pyi
│   │           │   │       │       ├── comparisons.pyi
│   │           │   │       │       ├── constants.pyi
│   │           │   │       │       ├── ctypeslib.pyi
│   │           │   │       │       ├── datasource.pyi
│   │           │   │       │       ├── dtype.pyi
│   │           │   │       │       ├── einsumfunc.pyi
│   │           │   │       │       ├── emath.pyi
│   │           │   │       │       ├── fft.pyi
│   │           │   │       │       ├── flatiter.pyi
│   │           │   │       │       ├── fromnumeric.pyi
│   │           │   │       │       ├── getlimits.pyi
│   │           │   │       │       ├── histograms.pyi
│   │           │   │       │       ├── index_tricks.pyi
│   │           │   │       │       ├── lib_function_base.pyi
│   │           │   │       │       ├── lib_polynomial.pyi
│   │           │   │       │       ├── lib_utils.pyi
│   │           │   │       │       ├── lib_version.pyi
│   │           │   │       │       ├── linalg.pyi
│   │           │   │       │       ├── ma.pyi
│   │           │   │       │       ├── matrix.pyi
│   │           │   │       │       ├── memmap.pyi
│   │           │   │       │       ├── mod.pyi
│   │           │   │       │       ├── modules.pyi
│   │           │   │       │       ├── multiarray.pyi
│   │           │   │       │       ├── nbit_base_example.pyi
│   │           │   │       │       ├── ndarray_assignability.pyi
│   │           │   │       │       ├── ndarray_conversion.pyi
│   │           │   │       │       ├── ndarray_misc.pyi
│   │           │   │       │       ├── ndarray_shape_manipulation.pyi
│   │           │   │       │       ├── nditer.pyi
│   │           │   │       │       ├── nested_sequence.pyi
│   │           │   │       │       ├── npyio.pyi
│   │           │   │       │       ├── numeric.pyi
│   │           │   │       │       ├── numerictypes.pyi
│   │           │   │       │       ├── polynomial_polybase.pyi
│   │           │   │       │       ├── polynomial_polyutils.pyi
│   │           │   │       │       ├── polynomial_series.pyi
│   │           │   │       │       ├── random.pyi
│   │           │   │       │       ├── rec.pyi
│   │           │   │       │       ├── scalars.pyi
│   │           │   │       │       ├── shape_base.pyi
│   │           │   │       │       ├── shape.pyi
│   │           │   │       │       ├── stride_tricks.pyi
│   │           │   │       │       ├── strings.pyi
│   │           │   │       │       ├── testing.pyi
│   │           │   │       │       ├── twodim_base.pyi
│   │           │   │       │       ├── type_check.pyi
│   │           │   │       │       ├── ufunc_config.pyi
│   │           │   │       │       ├── ufunclike.pyi
│   │           │   │       │       ├── ufuncs.pyi
│   │           │   │       │       └── warnings_and_errors.pyi
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   ├── test_isfile.cpython-314.pyc
│   │           │   │       │   ├── test_runtime.cpython-314.pyc
│   │           │   │       │   └── test_typing.cpython-314.pyc
│   │           │   │       ├── test_isfile.py
│   │           │   │       ├── test_runtime.py
│   │           │   │       └── test_typing.py
│   │           │   ├── _utils
│   │           │   │   ├── _convertions.py
│   │           │   │   ├── _convertions.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __init__.pyi
│   │           │   │   ├── _inspect.py
│   │           │   │   ├── _inspect.pyi
│   │           │   │   ├── _pep440.py
│   │           │   │   ├── _pep440.pyi
│   │           │   │   └── __pycache__
│   │           │   │       ├── _convertions.cpython-314.pyc
│   │           │   │       ├── __init__.cpython-314.pyc
│   │           │   │       ├── _inspect.cpython-314.pyc
│   │           │   │       └── _pep440.cpython-314.pyc
│   │           │   ├── version.py
│   │           │   └── version.pyi
│   │           ├── numpy-2.4.2.dist-info
│   │           │   ├── entry_points.txt
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   ├── LICENSE.txt
│   │           │   │   └── numpy
│   │           │   │       ├── _core
│   │           │   │       │   ├── include
│   │           │   │       │   │   └── numpy
│   │           │   │       │   │       └── libdivide
│   │           │   │       │   │           └── LICENSE.txt
│   │           │   │       │   └── src
│   │           │   │       │       ├── common
│   │           │   │       │       │   └── pythoncapi-compat
│   │           │   │       │       │       └── COPYING
│   │           │   │       │       ├── highway
│   │           │   │       │       │   └── LICENSE
│   │           │   │       │       ├── multiarray
│   │           │   │       │       │   └── dragon4_LICENSE.txt
│   │           │   │       │       ├── npysort
│   │           │   │       │       │   └── x86-simd-sort
│   │           │   │       │       │       └── LICENSE.md
│   │           │   │       │       └── umath
│   │           │   │       │           └── svml
│   │           │   │       │               └── LICENSE
│   │           │   │       ├── fft
│   │           │   │       │   └── pocketfft
│   │           │   │       │       └── LICENSE.md
│   │           │   │       ├── linalg
│   │           │   │       │   └── lapack_lite
│   │           │   │       │       └── LICENSE.txt
│   │           │   │       ├── ma
│   │           │   │       │   └── LICENSE
│   │           │   │       └── random
│   │           │   │           ├── LICENSE.md
│   │           │   │           └── src
│   │           │   │               ├── distributions
│   │           │   │               │   └── LICENSE.md
│   │           │   │               ├── mt19937
│   │           │   │               │   └── LICENSE.md
│   │           │   │               ├── pcg64
│   │           │   │               │   └── LICENSE.md
│   │           │   │               ├── philox
│   │           │   │               │   └── LICENSE.md
│   │           │   │               ├── sfc64
│   │           │   │               │   └── LICENSE.md
│   │           │   │               └── splitmix64
│   │           │   │                   └── LICENSE.md
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── numpy.libs
│   │           │   ├── libgfortran-040039e1-0352e75f.so.5.0.0
│   │           │   ├── libquadmath-96973f99-934c22de.so.0.0.0
│   │           │   └── libscipy_openblas64_-096271d3.so
│   │           ├── pip
│   │           │   ├── __init__.py
│   │           │   ├── _internal
│   │           │   │   ├── build_env.py
│   │           │   │   ├── cache.py
│   │           │   │   ├── cli
│   │           │   │   │   ├── autocompletion.py
│   │           │   │   │   ├── base_command.py
│   │           │   │   │   ├── cmdoptions.py
│   │           │   │   │   ├── command_context.py
│   │           │   │   │   ├── index_command.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── main_parser.py
│   │           │   │   │   ├── main.py
│   │           │   │   │   ├── parser.py
│   │           │   │   │   ├── progress_bars.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── autocompletion.cpython-314.pyc
│   │           │   │   │   │   ├── base_command.cpython-314.pyc
│   │           │   │   │   │   ├── cmdoptions.cpython-314.pyc
│   │           │   │   │   │   ├── command_context.cpython-314.pyc
│   │           │   │   │   │   ├── index_command.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── main.cpython-314.pyc
│   │           │   │   │   │   ├── main_parser.cpython-314.pyc
│   │           │   │   │   │   ├── parser.cpython-314.pyc
│   │           │   │   │   │   ├── progress_bars.cpython-314.pyc
│   │           │   │   │   │   ├── req_command.cpython-314.pyc
│   │           │   │   │   │   ├── spinners.cpython-314.pyc
│   │           │   │   │   │   └── status_codes.cpython-314.pyc
│   │           │   │   │   ├── req_command.py
│   │           │   │   │   ├── spinners.py
│   │           │   │   │   └── status_codes.py
│   │           │   │   ├── commands
│   │           │   │   │   ├── cache.py
│   │           │   │   │   ├── check.py
│   │           │   │   │   ├── completion.py
│   │           │   │   │   ├── configuration.py
│   │           │   │   │   ├── debug.py
│   │           │   │   │   ├── download.py
│   │           │   │   │   ├── freeze.py
│   │           │   │   │   ├── hash.py
│   │           │   │   │   ├── help.py
│   │           │   │   │   ├── index.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── inspect.py
│   │           │   │   │   ├── install.py
│   │           │   │   │   ├── list.py
│   │           │   │   │   ├── lock.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── cache.cpython-314.pyc
│   │           │   │   │   │   ├── check.cpython-314.pyc
│   │           │   │   │   │   ├── completion.cpython-314.pyc
│   │           │   │   │   │   ├── configuration.cpython-314.pyc
│   │           │   │   │   │   ├── debug.cpython-314.pyc
│   │           │   │   │   │   ├── download.cpython-314.pyc
│   │           │   │   │   │   ├── freeze.cpython-314.pyc
│   │           │   │   │   │   ├── hash.cpython-314.pyc
│   │           │   │   │   │   ├── help.cpython-314.pyc
│   │           │   │   │   │   ├── index.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── inspect.cpython-314.pyc
│   │           │   │   │   │   ├── install.cpython-314.pyc
│   │           │   │   │   │   ├── list.cpython-314.pyc
│   │           │   │   │   │   ├── lock.cpython-314.pyc
│   │           │   │   │   │   ├── search.cpython-314.pyc
│   │           │   │   │   │   ├── show.cpython-314.pyc
│   │           │   │   │   │   ├── uninstall.cpython-314.pyc
│   │           │   │   │   │   └── wheel.cpython-314.pyc
│   │           │   │   │   ├── search.py
│   │           │   │   │   ├── show.py
│   │           │   │   │   ├── uninstall.py
│   │           │   │   │   └── wheel.py
│   │           │   │   ├── configuration.py
│   │           │   │   ├── distributions
│   │           │   │   │   ├── base.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── installed.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── base.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── installed.cpython-314.pyc
│   │           │   │   │   │   ├── sdist.cpython-314.pyc
│   │           │   │   │   │   └── wheel.cpython-314.pyc
│   │           │   │   │   ├── sdist.py
│   │           │   │   │   └── wheel.py
│   │           │   │   ├── exceptions.py
│   │           │   │   ├── index
│   │           │   │   │   ├── collector.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── package_finder.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── collector.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── package_finder.cpython-314.pyc
│   │           │   │   │   │   └── sources.cpython-314.pyc
│   │           │   │   │   └── sources.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── locations
│   │           │   │   │   ├── base.py
│   │           │   │   │   ├── _distutils.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── base.cpython-314.pyc
│   │           │   │   │   │   ├── _distutils.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   └── _sysconfig.cpython-314.pyc
│   │           │   │   │   └── _sysconfig.py
│   │           │   │   ├── main.py
│   │           │   │   ├── metadata
│   │           │   │   │   ├── base.py
│   │           │   │   │   ├── importlib
│   │           │   │   │   │   ├── _compat.py
│   │           │   │   │   │   ├── _dists.py
│   │           │   │   │   │   ├── _envs.py
│   │           │   │   │   │   ├── __init__.py
│   │           │   │   │   │   └── __pycache__
│   │           │   │   │   │       ├── _compat.cpython-314.pyc
│   │           │   │   │   │       ├── _dists.cpython-314.pyc
│   │           │   │   │   │       ├── _envs.cpython-314.pyc
│   │           │   │   │   │       └── __init__.cpython-314.pyc
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── _json.py
│   │           │   │   │   ├── pkg_resources.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       ├── base.cpython-314.pyc
│   │           │   │   │       ├── __init__.cpython-314.pyc
│   │           │   │   │       ├── _json.cpython-314.pyc
│   │           │   │   │       └── pkg_resources.cpython-314.pyc
│   │           │   │   ├── models
│   │           │   │   │   ├── candidate.py
│   │           │   │   │   ├── direct_url.py
│   │           │   │   │   ├── format_control.py
│   │           │   │   │   ├── index.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── installation_report.py
│   │           │   │   │   ├── link.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── candidate.cpython-314.pyc
│   │           │   │   │   │   ├── direct_url.cpython-314.pyc
│   │           │   │   │   │   ├── format_control.cpython-314.pyc
│   │           │   │   │   │   ├── index.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── installation_report.cpython-314.pyc
│   │           │   │   │   │   ├── link.cpython-314.pyc
│   │           │   │   │   │   ├── release_control.cpython-314.pyc
│   │           │   │   │   │   ├── scheme.cpython-314.pyc
│   │           │   │   │   │   ├── search_scope.cpython-314.pyc
│   │           │   │   │   │   ├── selection_prefs.cpython-314.pyc
│   │           │   │   │   │   ├── target_python.cpython-314.pyc
│   │           │   │   │   │   └── wheel.cpython-314.pyc
│   │           │   │   │   ├── release_control.py
│   │           │   │   │   ├── scheme.py
│   │           │   │   │   ├── search_scope.py
│   │           │   │   │   ├── selection_prefs.py
│   │           │   │   │   ├── target_python.py
│   │           │   │   │   └── wheel.py
│   │           │   │   ├── network
│   │           │   │   │   ├── auth.py
│   │           │   │   │   ├── cache.py
│   │           │   │   │   ├── download.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── lazy_wheel.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── auth.cpython-314.pyc
│   │           │   │   │   │   ├── cache.cpython-314.pyc
│   │           │   │   │   │   ├── download.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── lazy_wheel.cpython-314.pyc
│   │           │   │   │   │   ├── session.cpython-314.pyc
│   │           │   │   │   │   ├── utils.cpython-314.pyc
│   │           │   │   │   │   └── xmlrpc.cpython-314.pyc
│   │           │   │   │   ├── session.py
│   │           │   │   │   ├── utils.py
│   │           │   │   │   └── xmlrpc.py
│   │           │   │   ├── operations
│   │           │   │   │   ├── build
│   │           │   │   │   │   ├── build_tracker.py
│   │           │   │   │   │   ├── __init__.py
│   │           │   │   │   │   ├── metadata_editable.py
│   │           │   │   │   │   ├── metadata.py
│   │           │   │   │   │   ├── __pycache__
│   │           │   │   │   │   │   ├── build_tracker.cpython-314.pyc
│   │           │   │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   │   ├── metadata.cpython-314.pyc
│   │           │   │   │   │   │   ├── metadata_editable.cpython-314.pyc
│   │           │   │   │   │   │   ├── wheel.cpython-314.pyc
│   │           │   │   │   │   │   └── wheel_editable.cpython-314.pyc
│   │           │   │   │   │   ├── wheel_editable.py
│   │           │   │   │   │   └── wheel.py
│   │           │   │   │   ├── check.py
│   │           │   │   │   ├── freeze.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── install
│   │           │   │   │   │   ├── __init__.py
│   │           │   │   │   │   ├── __pycache__
│   │           │   │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   │   └── wheel.cpython-314.pyc
│   │           │   │   │   │   └── wheel.py
│   │           │   │   │   ├── prepare.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       ├── check.cpython-314.pyc
│   │           │   │   │       ├── freeze.cpython-314.pyc
│   │           │   │   │       ├── __init__.cpython-314.pyc
│   │           │   │   │       └── prepare.cpython-314.pyc
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── build_env.cpython-314.pyc
│   │           │   │   │   ├── cache.cpython-314.pyc
│   │           │   │   │   ├── configuration.cpython-314.pyc
│   │           │   │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── main.cpython-314.pyc
│   │           │   │   │   ├── pyproject.cpython-314.pyc
│   │           │   │   │   ├── self_outdated_check.cpython-314.pyc
│   │           │   │   │   └── wheel_builder.cpython-314.pyc
│   │           │   │   ├── pyproject.py
│   │           │   │   ├── req
│   │           │   │   │   ├── constructors.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── pep723.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── constructors.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── pep723.cpython-314.pyc
│   │           │   │   │   │   ├── req_dependency_group.cpython-314.pyc
│   │           │   │   │   │   ├── req_file.cpython-314.pyc
│   │           │   │   │   │   ├── req_install.cpython-314.pyc
│   │           │   │   │   │   ├── req_set.cpython-314.pyc
│   │           │   │   │   │   └── req_uninstall.cpython-314.pyc
│   │           │   │   │   ├── req_dependency_group.py
│   │           │   │   │   ├── req_file.py
│   │           │   │   │   ├── req_install.py
│   │           │   │   │   ├── req_set.py
│   │           │   │   │   └── req_uninstall.py
│   │           │   │   ├── resolution
│   │           │   │   │   ├── base.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── legacy
│   │           │   │   │   │   ├── __init__.py
│   │           │   │   │   │   ├── __pycache__
│   │           │   │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   │   └── resolver.cpython-314.pyc
│   │           │   │   │   │   └── resolver.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── base.cpython-314.pyc
│   │           │   │   │   │   └── __init__.cpython-314.pyc
│   │           │   │   │   └── resolvelib
│   │           │   │   │       ├── base.py
│   │           │   │   │       ├── candidates.py
│   │           │   │   │       ├── factory.py
│   │           │   │   │       ├── found_candidates.py
│   │           │   │   │       ├── __init__.py
│   │           │   │   │       ├── provider.py
│   │           │   │   │       ├── __pycache__
│   │           │   │   │       │   ├── base.cpython-314.pyc
│   │           │   │   │       │   ├── candidates.cpython-314.pyc
│   │           │   │   │       │   ├── factory.cpython-314.pyc
│   │           │   │   │       │   ├── found_candidates.cpython-314.pyc
│   │           │   │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │   │       │   ├── provider.cpython-314.pyc
│   │           │   │   │       │   ├── reporter.cpython-314.pyc
│   │           │   │   │       │   ├── requirements.cpython-314.pyc
│   │           │   │   │       │   └── resolver.cpython-314.pyc
│   │           │   │   │       ├── reporter.py
│   │           │   │   │       ├── requirements.py
│   │           │   │   │       └── resolver.py
│   │           │   │   ├── self_outdated_check.py
│   │           │   │   ├── utils
│   │           │   │   │   ├── appdirs.py
│   │           │   │   │   ├── compatibility_tags.py
│   │           │   │   │   ├── compat.py
│   │           │   │   │   ├── datetime.py
│   │           │   │   │   ├── deprecation.py
│   │           │   │   │   ├── direct_url_helpers.py
│   │           │   │   │   ├── egg_link.py
│   │           │   │   │   ├── entrypoints.py
│   │           │   │   │   ├── filesystem.py
│   │           │   │   │   ├── filetypes.py
│   │           │   │   │   ├── glibc.py
│   │           │   │   │   ├── hashes.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── _jaraco_text.py
│   │           │   │   │   ├── logging.py
│   │           │   │   │   ├── _log.py
│   │           │   │   │   ├── misc.py
│   │           │   │   │   ├── packaging.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── appdirs.cpython-314.pyc
│   │           │   │   │   │   ├── compat.cpython-314.pyc
│   │           │   │   │   │   ├── compatibility_tags.cpython-314.pyc
│   │           │   │   │   │   ├── datetime.cpython-314.pyc
│   │           │   │   │   │   ├── deprecation.cpython-314.pyc
│   │           │   │   │   │   ├── direct_url_helpers.cpython-314.pyc
│   │           │   │   │   │   ├── egg_link.cpython-314.pyc
│   │           │   │   │   │   ├── entrypoints.cpython-314.pyc
│   │           │   │   │   │   ├── filesystem.cpython-314.pyc
│   │           │   │   │   │   ├── filetypes.cpython-314.pyc
│   │           │   │   │   │   ├── glibc.cpython-314.pyc
│   │           │   │   │   │   ├── hashes.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── _jaraco_text.cpython-314.pyc
│   │           │   │   │   │   ├── _log.cpython-314.pyc
│   │           │   │   │   │   ├── logging.cpython-314.pyc
│   │           │   │   │   │   ├── misc.cpython-314.pyc
│   │           │   │   │   │   ├── packaging.cpython-314.pyc
│   │           │   │   │   │   ├── pylock.cpython-314.pyc
│   │           │   │   │   │   ├── retry.cpython-314.pyc
│   │           │   │   │   │   ├── subprocess.cpython-314.pyc
│   │           │   │   │   │   ├── temp_dir.cpython-314.pyc
│   │           │   │   │   │   ├── unpacking.cpython-314.pyc
│   │           │   │   │   │   ├── urls.cpython-314.pyc
│   │           │   │   │   │   ├── virtualenv.cpython-314.pyc
│   │           │   │   │   │   └── wheel.cpython-314.pyc
│   │           │   │   │   ├── pylock.py
│   │           │   │   │   ├── retry.py
│   │           │   │   │   ├── subprocess.py
│   │           │   │   │   ├── temp_dir.py
│   │           │   │   │   ├── unpacking.py
│   │           │   │   │   ├── urls.py
│   │           │   │   │   ├── virtualenv.py
│   │           │   │   │   └── wheel.py
│   │           │   │   ├── vcs
│   │           │   │   │   ├── bazaar.py
│   │           │   │   │   ├── git.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── mercurial.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── bazaar.cpython-314.pyc
│   │           │   │   │   │   ├── git.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── mercurial.cpython-314.pyc
│   │           │   │   │   │   ├── subversion.cpython-314.pyc
│   │           │   │   │   │   └── versioncontrol.cpython-314.pyc
│   │           │   │   │   ├── subversion.py
│   │           │   │   │   └── versioncontrol.py
│   │           │   │   └── wheel_builder.py
│   │           │   ├── __main__.py
│   │           │   ├── __pip-runner__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── __main__.cpython-314.pyc
│   │           │   │   └── __pip-runner__.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   └── _vendor
│   │           │       ├── cachecontrol
│   │           │       │   ├── adapter.py
│   │           │       │   ├── cache.py
│   │           │       │   ├── caches
│   │           │       │   │   ├── file_cache.py
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── __pycache__
│   │           │       │   │   │   ├── file_cache.cpython-314.pyc
│   │           │       │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   └── redis_cache.cpython-314.pyc
│   │           │       │   │   └── redis_cache.py
│   │           │       │   ├── _cmd.py
│   │           │       │   ├── controller.py
│   │           │       │   ├── filewrapper.py
│   │           │       │   ├── heuristics.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE.txt
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── adapter.cpython-314.pyc
│   │           │       │   │   ├── cache.cpython-314.pyc
│   │           │       │   │   ├── _cmd.cpython-314.pyc
│   │           │       │   │   ├── controller.cpython-314.pyc
│   │           │       │   │   ├── filewrapper.cpython-314.pyc
│   │           │       │   │   ├── heuristics.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── serialize.cpython-314.pyc
│   │           │       │   │   └── wrapper.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   ├── serialize.py
│   │           │       │   └── wrapper.py
│   │           │       ├── certifi
│   │           │       │   ├── cacert.pem
│   │           │       │   ├── core.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── __main__.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── core.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   └── __main__.cpython-314.pyc
│   │           │       │   └── py.typed
│   │           │       ├── dependency_groups
│   │           │       │   ├── _implementation.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE.txt
│   │           │       │   ├── _lint_dependency_groups.py
│   │           │       │   ├── __main__.py
│   │           │       │   ├── _pip_wrapper.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── _implementation.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── _lint_dependency_groups.cpython-314.pyc
│   │           │       │   │   ├── __main__.cpython-314.pyc
│   │           │       │   │   ├── _pip_wrapper.cpython-314.pyc
│   │           │       │   │   └── _toml_compat.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   └── _toml_compat.py
│   │           │       ├── distlib
│   │           │       │   ├── compat.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE.txt
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── compat.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── resources.cpython-314.pyc
│   │           │       │   │   ├── scripts.cpython-314.pyc
│   │           │       │   │   └── util.cpython-314.pyc
│   │           │       │   ├── resources.py
│   │           │       │   ├── scripts.py
│   │           │       │   ├── t32.exe
│   │           │       │   ├── t64-arm.exe
│   │           │       │   ├── t64.exe
│   │           │       │   ├── util.py
│   │           │       │   ├── w32.exe
│   │           │       │   ├── w64-arm.exe
│   │           │       │   └── w64.exe
│   │           │       ├── distro
│   │           │       │   ├── distro.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── __main__.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── distro.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   └── __main__.cpython-314.pyc
│   │           │       │   └── py.typed
│   │           │       ├── idna
│   │           │       │   ├── codec.py
│   │           │       │   ├── compat.py
│   │           │       │   ├── core.py
│   │           │       │   ├── idnadata.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── intranges.py
│   │           │       │   ├── LICENSE.md
│   │           │       │   ├── package_data.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── codec.cpython-314.pyc
│   │           │       │   │   ├── compat.cpython-314.pyc
│   │           │       │   │   ├── core.cpython-314.pyc
│   │           │       │   │   ├── idnadata.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── intranges.cpython-314.pyc
│   │           │       │   │   ├── package_data.cpython-314.pyc
│   │           │       │   │   └── uts46data.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   └── uts46data.py
│   │           │       ├── __init__.py
│   │           │       ├── msgpack
│   │           │       │   ├── COPYING
│   │           │       │   ├── exceptions.py
│   │           │       │   ├── ext.py
│   │           │       │   ├── fallback.py
│   │           │       │   ├── __init__.py
│   │           │       │   └── __pycache__
│   │           │       │       ├── exceptions.cpython-314.pyc
│   │           │       │       ├── ext.cpython-314.pyc
│   │           │       │       ├── fallback.cpython-314.pyc
│   │           │       │       └── __init__.cpython-314.pyc
│   │           │       ├── packaging
│   │           │       │   ├── _elffile.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── LICENSE.APACHE
│   │           │       │   ├── LICENSE.BSD
│   │           │       │   ├── licenses
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── __pycache__
│   │           │       │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   └── _spdx.cpython-314.pyc
│   │           │       │   │   └── _spdx.py
│   │           │       │   ├── _manylinux.py
│   │           │       │   ├── markers.py
│   │           │       │   ├── metadata.py
│   │           │       │   ├── _musllinux.py
│   │           │       │   ├── _parser.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── _elffile.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── _manylinux.cpython-314.pyc
│   │           │       │   │   ├── markers.cpython-314.pyc
│   │           │       │   │   ├── metadata.cpython-314.pyc
│   │           │       │   │   ├── _musllinux.cpython-314.pyc
│   │           │       │   │   ├── _parser.cpython-314.pyc
│   │           │       │   │   ├── pylock.cpython-314.pyc
│   │           │       │   │   ├── requirements.cpython-314.pyc
│   │           │       │   │   ├── specifiers.cpython-314.pyc
│   │           │       │   │   ├── _structures.cpython-314.pyc
│   │           │       │   │   ├── tags.cpython-314.pyc
│   │           │       │   │   ├── _tokenizer.cpython-314.pyc
│   │           │       │   │   ├── utils.cpython-314.pyc
│   │           │       │   │   └── version.cpython-314.pyc
│   │           │       │   ├── pylock.py
│   │           │       │   ├── py.typed
│   │           │       │   ├── requirements.py
│   │           │       │   ├── specifiers.py
│   │           │       │   ├── _structures.py
│   │           │       │   ├── tags.py
│   │           │       │   ├── _tokenizer.py
│   │           │       │   ├── utils.py
│   │           │       │   └── version.py
│   │           │       ├── pkg_resources
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   └── __pycache__
│   │           │       │       └── __init__.cpython-314.pyc
│   │           │       ├── platformdirs
│   │           │       │   ├── android.py
│   │           │       │   ├── api.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── macos.py
│   │           │       │   ├── __main__.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── android.cpython-314.pyc
│   │           │       │   │   ├── api.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── macos.cpython-314.pyc
│   │           │       │   │   ├── __main__.cpython-314.pyc
│   │           │       │   │   ├── unix.cpython-314.pyc
│   │           │       │   │   ├── version.cpython-314.pyc
│   │           │       │   │   └── windows.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   ├── unix.py
│   │           │       │   ├── version.py
│   │           │       │   └── windows.py
│   │           │       ├── __pycache__
│   │           │       │   └── __init__.cpython-314.pyc
│   │           │       ├── pygments
│   │           │       │   ├── console.py
│   │           │       │   ├── filter.py
│   │           │       │   ├── filters
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   └── __pycache__
│   │           │       │   │       └── __init__.cpython-314.pyc
│   │           │       │   ├── formatter.py
│   │           │       │   ├── formatters
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── _mapping.py
│   │           │       │   │   └── __pycache__
│   │           │       │   │       ├── __init__.cpython-314.pyc
│   │           │       │   │       └── _mapping.cpython-314.pyc
│   │           │       │   ├── __init__.py
│   │           │       │   ├── lexer.py
│   │           │       │   ├── lexers
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── _mapping.py
│   │           │       │   │   ├── __pycache__
│   │           │       │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   ├── _mapping.cpython-314.pyc
│   │           │       │   │   │   └── python.cpython-314.pyc
│   │           │       │   │   └── python.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── __main__.py
│   │           │       │   ├── modeline.py
│   │           │       │   ├── plugin.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── console.cpython-314.pyc
│   │           │       │   │   ├── filter.cpython-314.pyc
│   │           │       │   │   ├── formatter.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── lexer.cpython-314.pyc
│   │           │       │   │   ├── __main__.cpython-314.pyc
│   │           │       │   │   ├── modeline.cpython-314.pyc
│   │           │       │   │   ├── plugin.cpython-314.pyc
│   │           │       │   │   ├── regexopt.cpython-314.pyc
│   │           │       │   │   ├── scanner.cpython-314.pyc
│   │           │       │   │   ├── sphinxext.cpython-314.pyc
│   │           │       │   │   ├── style.cpython-314.pyc
│   │           │       │   │   ├── token.cpython-314.pyc
│   │           │       │   │   ├── unistring.cpython-314.pyc
│   │           │       │   │   └── util.cpython-314.pyc
│   │           │       │   ├── regexopt.py
│   │           │       │   ├── scanner.py
│   │           │       │   ├── sphinxext.py
│   │           │       │   ├── style.py
│   │           │       │   ├── styles
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── _mapping.py
│   │           │       │   │   └── __pycache__
│   │           │       │   │       ├── __init__.cpython-314.pyc
│   │           │       │   │       └── _mapping.cpython-314.pyc
│   │           │       │   ├── token.py
│   │           │       │   ├── unistring.py
│   │           │       │   └── util.py
│   │           │       ├── pyproject_hooks
│   │           │       │   ├── _impl.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── _in_process
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── _in_process.py
│   │           │       │   │   └── __pycache__
│   │           │       │   │       ├── __init__.cpython-314.pyc
│   │           │       │   │       └── _in_process.cpython-314.pyc
│   │           │       │   ├── LICENSE
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── _impl.cpython-314.pyc
│   │           │       │   │   └── __init__.cpython-314.pyc
│   │           │       │   └── py.typed
│   │           │       ├── README.rst
│   │           │       ├── requests
│   │           │       │   ├── adapters.py
│   │           │       │   ├── api.py
│   │           │       │   ├── auth.py
│   │           │       │   ├── certs.py
│   │           │       │   ├── compat.py
│   │           │       │   ├── cookies.py
│   │           │       │   ├── exceptions.py
│   │           │       │   ├── help.py
│   │           │       │   ├── hooks.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── _internal_utils.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── models.py
│   │           │       │   ├── packages.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── adapters.cpython-314.pyc
│   │           │       │   │   ├── api.cpython-314.pyc
│   │           │       │   │   ├── auth.cpython-314.pyc
│   │           │       │   │   ├── certs.cpython-314.pyc
│   │           │       │   │   ├── compat.cpython-314.pyc
│   │           │       │   │   ├── cookies.cpython-314.pyc
│   │           │       │   │   ├── exceptions.cpython-314.pyc
│   │           │       │   │   ├── help.cpython-314.pyc
│   │           │       │   │   ├── hooks.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── _internal_utils.cpython-314.pyc
│   │           │       │   │   ├── models.cpython-314.pyc
│   │           │       │   │   ├── packages.cpython-314.pyc
│   │           │       │   │   ├── sessions.cpython-314.pyc
│   │           │       │   │   ├── status_codes.cpython-314.pyc
│   │           │       │   │   ├── structures.cpython-314.pyc
│   │           │       │   │   ├── utils.cpython-314.pyc
│   │           │       │   │   └── __version__.cpython-314.pyc
│   │           │       │   ├── sessions.py
│   │           │       │   ├── status_codes.py
│   │           │       │   ├── structures.py
│   │           │       │   ├── utils.py
│   │           │       │   └── __version__.py
│   │           │       ├── resolvelib
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── providers.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── providers.cpython-314.pyc
│   │           │       │   │   ├── reporters.cpython-314.pyc
│   │           │       │   │   └── structs.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   ├── reporters.py
│   │           │       │   ├── resolvers
│   │           │       │   │   ├── abstract.py
│   │           │       │   │   ├── criterion.py
│   │           │       │   │   ├── exceptions.py
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── __pycache__
│   │           │       │   │   │   ├── abstract.cpython-314.pyc
│   │           │       │   │   │   ├── criterion.cpython-314.pyc
│   │           │       │   │   │   ├── exceptions.cpython-314.pyc
│   │           │       │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   └── resolution.cpython-314.pyc
│   │           │       │   │   └── resolution.py
│   │           │       │   └── structs.py
│   │           │       ├── rich
│   │           │       │   ├── abc.py
│   │           │       │   ├── align.py
│   │           │       │   ├── ansi.py
│   │           │       │   ├── bar.py
│   │           │       │   ├── box.py
│   │           │       │   ├── cells.py
│   │           │       │   ├── _cell_widths.py
│   │           │       │   ├── color.py
│   │           │       │   ├── color_triplet.py
│   │           │       │   ├── columns.py
│   │           │       │   ├── console.py
│   │           │       │   ├── constrain.py
│   │           │       │   ├── containers.py
│   │           │       │   ├── control.py
│   │           │       │   ├── default_styles.py
│   │           │       │   ├── diagnose.py
│   │           │       │   ├── _emoji_codes.py
│   │           │       │   ├── emoji.py
│   │           │       │   ├── _emoji_replace.py
│   │           │       │   ├── errors.py
│   │           │       │   ├── _export_format.py
│   │           │       │   ├── _extension.py
│   │           │       │   ├── _fileno.py
│   │           │       │   ├── file_proxy.py
│   │           │       │   ├── filesize.py
│   │           │       │   ├── highlighter.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── _inspect.py
│   │           │       │   ├── json.py
│   │           │       │   ├── jupyter.py
│   │           │       │   ├── layout.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── live.py
│   │           │       │   ├── live_render.py
│   │           │       │   ├── logging.py
│   │           │       │   ├── _log_render.py
│   │           │       │   ├── _loop.py
│   │           │       │   ├── __main__.py
│   │           │       │   ├── markup.py
│   │           │       │   ├── measure.py
│   │           │       │   ├── _null_file.py
│   │           │       │   ├── padding.py
│   │           │       │   ├── pager.py
│   │           │       │   ├── palette.py
│   │           │       │   ├── _palettes.py
│   │           │       │   ├── panel.py
│   │           │       │   ├── _pick.py
│   │           │       │   ├── pretty.py
│   │           │       │   ├── progress_bar.py
│   │           │       │   ├── progress.py
│   │           │       │   ├── prompt.py
│   │           │       │   ├── protocol.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── abc.cpython-314.pyc
│   │           │       │   │   ├── align.cpython-314.pyc
│   │           │       │   │   ├── ansi.cpython-314.pyc
│   │           │       │   │   ├── bar.cpython-314.pyc
│   │           │       │   │   ├── box.cpython-314.pyc
│   │           │       │   │   ├── cells.cpython-314.pyc
│   │           │       │   │   ├── _cell_widths.cpython-314.pyc
│   │           │       │   │   ├── color.cpython-314.pyc
│   │           │       │   │   ├── color_triplet.cpython-314.pyc
│   │           │       │   │   ├── columns.cpython-314.pyc
│   │           │       │   │   ├── console.cpython-314.pyc
│   │           │       │   │   ├── constrain.cpython-314.pyc
│   │           │       │   │   ├── containers.cpython-314.pyc
│   │           │       │   │   ├── control.cpython-314.pyc
│   │           │       │   │   ├── default_styles.cpython-314.pyc
│   │           │       │   │   ├── diagnose.cpython-314.pyc
│   │           │       │   │   ├── _emoji_codes.cpython-314.pyc
│   │           │       │   │   ├── emoji.cpython-314.pyc
│   │           │       │   │   ├── _emoji_replace.cpython-314.pyc
│   │           │       │   │   ├── errors.cpython-314.pyc
│   │           │       │   │   ├── _export_format.cpython-314.pyc
│   │           │       │   │   ├── _extension.cpython-314.pyc
│   │           │       │   │   ├── _fileno.cpython-314.pyc
│   │           │       │   │   ├── file_proxy.cpython-314.pyc
│   │           │       │   │   ├── filesize.cpython-314.pyc
│   │           │       │   │   ├── highlighter.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── _inspect.cpython-314.pyc
│   │           │       │   │   ├── json.cpython-314.pyc
│   │           │       │   │   ├── jupyter.cpython-314.pyc
│   │           │       │   │   ├── layout.cpython-314.pyc
│   │           │       │   │   ├── live.cpython-314.pyc
│   │           │       │   │   ├── live_render.cpython-314.pyc
│   │           │       │   │   ├── logging.cpython-314.pyc
│   │           │       │   │   ├── _log_render.cpython-314.pyc
│   │           │       │   │   ├── _loop.cpython-314.pyc
│   │           │       │   │   ├── __main__.cpython-314.pyc
│   │           │       │   │   ├── markup.cpython-314.pyc
│   │           │       │   │   ├── measure.cpython-314.pyc
│   │           │       │   │   ├── _null_file.cpython-314.pyc
│   │           │       │   │   ├── padding.cpython-314.pyc
│   │           │       │   │   ├── pager.cpython-314.pyc
│   │           │       │   │   ├── palette.cpython-314.pyc
│   │           │       │   │   ├── _palettes.cpython-314.pyc
│   │           │       │   │   ├── panel.cpython-314.pyc
│   │           │       │   │   ├── _pick.cpython-314.pyc
│   │           │       │   │   ├── pretty.cpython-314.pyc
│   │           │       │   │   ├── progress_bar.cpython-314.pyc
│   │           │       │   │   ├── progress.cpython-314.pyc
│   │           │       │   │   ├── prompt.cpython-314.pyc
│   │           │       │   │   ├── protocol.cpython-314.pyc
│   │           │       │   │   ├── _ratio.cpython-314.pyc
│   │           │       │   │   ├── region.cpython-314.pyc
│   │           │       │   │   ├── repr.cpython-314.pyc
│   │           │       │   │   ├── rule.cpython-314.pyc
│   │           │       │   │   ├── scope.cpython-314.pyc
│   │           │       │   │   ├── screen.cpython-314.pyc
│   │           │       │   │   ├── segment.cpython-314.pyc
│   │           │       │   │   ├── spinner.cpython-314.pyc
│   │           │       │   │   ├── _spinners.cpython-314.pyc
│   │           │       │   │   ├── _stack.cpython-314.pyc
│   │           │       │   │   ├── status.cpython-314.pyc
│   │           │       │   │   ├── style.cpython-314.pyc
│   │           │       │   │   ├── styled.cpython-314.pyc
│   │           │       │   │   ├── syntax.cpython-314.pyc
│   │           │       │   │   ├── table.cpython-314.pyc
│   │           │       │   │   ├── terminal_theme.cpython-314.pyc
│   │           │       │   │   ├── text.cpython-314.pyc
│   │           │       │   │   ├── theme.cpython-314.pyc
│   │           │       │   │   ├── themes.cpython-314.pyc
│   │           │       │   │   ├── _timer.cpython-314.pyc
│   │           │       │   │   ├── traceback.cpython-314.pyc
│   │           │       │   │   ├── tree.cpython-314.pyc
│   │           │       │   │   ├── _win32_console.cpython-314.pyc
│   │           │       │   │   ├── _windows.cpython-314.pyc
│   │           │       │   │   ├── _windows_renderer.cpython-314.pyc
│   │           │       │   │   └── _wrap.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   ├── _ratio.py
│   │           │       │   ├── region.py
│   │           │       │   ├── repr.py
│   │           │       │   ├── rule.py
│   │           │       │   ├── scope.py
│   │           │       │   ├── screen.py
│   │           │       │   ├── segment.py
│   │           │       │   ├── spinner.py
│   │           │       │   ├── _spinners.py
│   │           │       │   ├── _stack.py
│   │           │       │   ├── status.py
│   │           │       │   ├── styled.py
│   │           │       │   ├── style.py
│   │           │       │   ├── syntax.py
│   │           │       │   ├── table.py
│   │           │       │   ├── terminal_theme.py
│   │           │       │   ├── text.py
│   │           │       │   ├── theme.py
│   │           │       │   ├── themes.py
│   │           │       │   ├── _timer.py
│   │           │       │   ├── traceback.py
│   │           │       │   ├── tree.py
│   │           │       │   ├── _win32_console.py
│   │           │       │   ├── _windows.py
│   │           │       │   ├── _windows_renderer.py
│   │           │       │   └── _wrap.py
│   │           │       ├── tomli
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── _parser.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── _parser.cpython-314.pyc
│   │           │       │   │   ├── _re.cpython-314.pyc
│   │           │       │   │   └── _types.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   ├── _re.py
│   │           │       │   └── _types.py
│   │           │       ├── tomli_w
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   └── _writer.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   └── _writer.py
│   │           │       ├── truststore
│   │           │       │   ├── _api.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE
│   │           │       │   ├── _macos.py
│   │           │       │   ├── _openssl.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── _api.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── _macos.cpython-314.pyc
│   │           │       │   │   ├── _openssl.cpython-314.pyc
│   │           │       │   │   ├── _ssl_constants.cpython-314.pyc
│   │           │       │   │   └── _windows.cpython-314.pyc
│   │           │       │   ├── py.typed
│   │           │       │   ├── _ssl_constants.py
│   │           │       │   └── _windows.py
│   │           │       ├── urllib3
│   │           │       │   ├── _collections.py
│   │           │       │   ├── connectionpool.py
│   │           │       │   ├── connection.py
│   │           │       │   ├── contrib
│   │           │       │   │   ├── _appengine_environ.py
│   │           │       │   │   ├── appengine.py
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── ntlmpool.py
│   │           │       │   │   ├── __pycache__
│   │           │       │   │   │   ├── appengine.cpython-314.pyc
│   │           │       │   │   │   ├── _appengine_environ.cpython-314.pyc
│   │           │       │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   ├── ntlmpool.cpython-314.pyc
│   │           │       │   │   │   ├── pyopenssl.cpython-314.pyc
│   │           │       │   │   │   ├── securetransport.cpython-314.pyc
│   │           │       │   │   │   └── socks.cpython-314.pyc
│   │           │       │   │   ├── pyopenssl.py
│   │           │       │   │   ├── _securetransport
│   │           │       │   │   │   ├── bindings.py
│   │           │       │   │   │   ├── __init__.py
│   │           │       │   │   │   ├── low_level.py
│   │           │       │   │   │   └── __pycache__
│   │           │       │   │   │       ├── bindings.cpython-314.pyc
│   │           │       │   │   │       ├── __init__.cpython-314.pyc
│   │           │       │   │   │       └── low_level.cpython-314.pyc
│   │           │       │   │   ├── securetransport.py
│   │           │       │   │   └── socks.py
│   │           │       │   ├── exceptions.py
│   │           │       │   ├── fields.py
│   │           │       │   ├── filepost.py
│   │           │       │   ├── __init__.py
│   │           │       │   ├── LICENSE.txt
│   │           │       │   ├── packages
│   │           │       │   │   ├── backports
│   │           │       │   │   │   ├── __init__.py
│   │           │       │   │   │   ├── makefile.py
│   │           │       │   │   │   ├── __pycache__
│   │           │       │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   │   ├── makefile.cpython-314.pyc
│   │           │       │   │   │   │   └── weakref_finalize.cpython-314.pyc
│   │           │       │   │   │   └── weakref_finalize.py
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── __pycache__
│   │           │       │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   └── six.cpython-314.pyc
│   │           │       │   │   └── six.py
│   │           │       │   ├── poolmanager.py
│   │           │       │   ├── __pycache__
│   │           │       │   │   ├── _collections.cpython-314.pyc
│   │           │       │   │   ├── connection.cpython-314.pyc
│   │           │       │   │   ├── connectionpool.cpython-314.pyc
│   │           │       │   │   ├── exceptions.cpython-314.pyc
│   │           │       │   │   ├── fields.cpython-314.pyc
│   │           │       │   │   ├── filepost.cpython-314.pyc
│   │           │       │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   ├── poolmanager.cpython-314.pyc
│   │           │       │   │   ├── request.cpython-314.pyc
│   │           │       │   │   ├── response.cpython-314.pyc
│   │           │       │   │   └── _version.cpython-314.pyc
│   │           │       │   ├── request.py
│   │           │       │   ├── response.py
│   │           │       │   ├── util
│   │           │       │   │   ├── connection.py
│   │           │       │   │   ├── __init__.py
│   │           │       │   │   ├── proxy.py
│   │           │       │   │   ├── __pycache__
│   │           │       │   │   │   ├── connection.cpython-314.pyc
│   │           │       │   │   │   ├── __init__.cpython-314.pyc
│   │           │       │   │   │   ├── proxy.cpython-314.pyc
│   │           │       │   │   │   ├── queue.cpython-314.pyc
│   │           │       │   │   │   ├── request.cpython-314.pyc
│   │           │       │   │   │   ├── response.cpython-314.pyc
│   │           │       │   │   │   ├── retry.cpython-314.pyc
│   │           │       │   │   │   ├── ssl_.cpython-314.pyc
│   │           │       │   │   │   ├── ssl_match_hostname.cpython-314.pyc
│   │           │       │   │   │   ├── ssltransport.cpython-314.pyc
│   │           │       │   │   │   ├── timeout.cpython-314.pyc
│   │           │       │   │   │   ├── url.cpython-314.pyc
│   │           │       │   │   │   └── wait.cpython-314.pyc
│   │           │       │   │   ├── queue.py
│   │           │       │   │   ├── request.py
│   │           │       │   │   ├── response.py
│   │           │       │   │   ├── retry.py
│   │           │       │   │   ├── ssl_match_hostname.py
│   │           │       │   │   ├── ssl_.py
│   │           │       │   │   ├── ssltransport.py
│   │           │       │   │   ├── timeout.py
│   │           │       │   │   ├── url.py
│   │           │       │   │   └── wait.py
│   │           │       │   └── _version.py
│   │           │       └── vendor.txt
│   │           ├── pip-26.0.1.dist-info
│   │           │   ├── entry_points.txt
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   ├── AUTHORS.txt
│   │           │   │   ├── LICENSE.txt
│   │           │   │   └── src
│   │           │   │       └── pip
│   │           │   │           └── _vendor
│   │           │   │               ├── cachecontrol
│   │           │   │               │   └── LICENSE.txt
│   │           │   │               ├── certifi
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── dependency_groups
│   │           │   │               │   └── LICENSE.txt
│   │           │   │               ├── distlib
│   │           │   │               │   └── LICENSE.txt
│   │           │   │               ├── distro
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── idna
│   │           │   │               │   └── LICENSE.md
│   │           │   │               ├── msgpack
│   │           │   │               │   └── COPYING
│   │           │   │               ├── packaging
│   │           │   │               │   ├── LICENSE
│   │           │   │               │   ├── LICENSE.APACHE
│   │           │   │               │   └── LICENSE.BSD
│   │           │   │               ├── pkg_resources
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── platformdirs
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── pygments
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── pyproject_hooks
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── requests
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── resolvelib
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── rich
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── tomli
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── tomli_w
│   │           │   │               │   └── LICENSE
│   │           │   │               ├── truststore
│   │           │   │               │   └── LICENSE
│   │           │   │               └── urllib3
│   │           │   │                   └── LICENSE.txt
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── REQUESTED
│   │           │   └── WHEEL
│   │           ├── portalocker
│   │           │   ├── __about__.py
│   │           │   ├── constants.py
│   │           │   ├── exceptions.py
│   │           │   ├── __init__.py
│   │           │   ├── __main__.py
│   │           │   ├── portalocker.py
│   │           │   ├── __pycache__
│   │           │   │   ├── __about__.cpython-314.pyc
│   │           │   │   ├── constants.cpython-314.pyc
│   │           │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── __main__.cpython-314.pyc
│   │           │   │   ├── portalocker.cpython-314.pyc
│   │           │   │   ├── redis.cpython-314.pyc
│   │           │   │   ├── types.cpython-314.pyc
│   │           │   │   └── utils.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── redis.py
│   │           │   ├── types.py
│   │           │   └── utils.py
│   │           ├── portalocker-3.2.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── protobuf-6.33.5.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── __pycache__
│   │           │   └── typing_extensions.cpython-314.pyc
│   │           ├── pydantic
│   │           │   ├── aliases.py
│   │           │   ├── alias_generators.py
│   │           │   ├── annotated_handlers.py
│   │           │   ├── class_validators.py
│   │           │   ├── color.py
│   │           │   ├── config.py
│   │           │   ├── dataclasses.py
│   │           │   ├── datetime_parse.py
│   │           │   ├── decorator.py
│   │           │   ├── deprecated
│   │           │   │   ├── class_validators.py
│   │           │   │   ├── config.py
│   │           │   │   ├── copy_internals.py
│   │           │   │   ├── decorator.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── json.py
│   │           │   │   ├── parse.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── class_validators.cpython-314.pyc
│   │           │   │   │   ├── config.cpython-314.pyc
│   │           │   │   │   ├── copy_internals.cpython-314.pyc
│   │           │   │   │   ├── decorator.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── json.cpython-314.pyc
│   │           │   │   │   ├── parse.cpython-314.pyc
│   │           │   │   │   └── tools.cpython-314.pyc
│   │           │   │   └── tools.py
│   │           │   ├── env_settings.py
│   │           │   ├── errors.py
│   │           │   ├── error_wrappers.py
│   │           │   ├── experimental
│   │           │   │   ├── arguments_schema.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── missing_sentinel.py
│   │           │   │   ├── pipeline.py
│   │           │   │   └── __pycache__
│   │           │   │       ├── arguments_schema.cpython-314.pyc
│   │           │   │       ├── __init__.cpython-314.pyc
│   │           │   │       ├── missing_sentinel.cpython-314.pyc
│   │           │   │       └── pipeline.cpython-314.pyc
│   │           │   ├── fields.py
│   │           │   ├── functional_serializers.py
│   │           │   ├── functional_validators.py
│   │           │   ├── generics.py
│   │           │   ├── __init__.py
│   │           │   ├── _internal
│   │           │   │   ├── _config.py
│   │           │   │   ├── _core_metadata.py
│   │           │   │   ├── _core_utils.py
│   │           │   │   ├── _dataclasses.py
│   │           │   │   ├── _decorators.py
│   │           │   │   ├── _decorators_v1.py
│   │           │   │   ├── _discriminated_union.py
│   │           │   │   ├── _docs_extraction.py
│   │           │   │   ├── _fields.py
│   │           │   │   ├── _forward_ref.py
│   │           │   │   ├── _generate_schema.py
│   │           │   │   ├── _generics.py
│   │           │   │   ├── _git.py
│   │           │   │   ├── _import_utils.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── _internal_dataclass.py
│   │           │   │   ├── _known_annotated_metadata.py
│   │           │   │   ├── _mock_val_ser.py
│   │           │   │   ├── _model_construction.py
│   │           │   │   ├── _namespace_utils.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── _config.cpython-314.pyc
│   │           │   │   │   ├── _core_metadata.cpython-314.pyc
│   │           │   │   │   ├── _core_utils.cpython-314.pyc
│   │           │   │   │   ├── _dataclasses.cpython-314.pyc
│   │           │   │   │   ├── _decorators.cpython-314.pyc
│   │           │   │   │   ├── _decorators_v1.cpython-314.pyc
│   │           │   │   │   ├── _discriminated_union.cpython-314.pyc
│   │           │   │   │   ├── _docs_extraction.cpython-314.pyc
│   │           │   │   │   ├── _fields.cpython-314.pyc
│   │           │   │   │   ├── _forward_ref.cpython-314.pyc
│   │           │   │   │   ├── _generate_schema.cpython-314.pyc
│   │           │   │   │   ├── _generics.cpython-314.pyc
│   │           │   │   │   ├── _git.cpython-314.pyc
│   │           │   │   │   ├── _import_utils.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _internal_dataclass.cpython-314.pyc
│   │           │   │   │   ├── _known_annotated_metadata.cpython-314.pyc
│   │           │   │   │   ├── _mock_val_ser.cpython-314.pyc
│   │           │   │   │   ├── _model_construction.cpython-314.pyc
│   │           │   │   │   ├── _namespace_utils.cpython-314.pyc
│   │           │   │   │   ├── _repr.cpython-314.pyc
│   │           │   │   │   ├── _schema_gather.cpython-314.pyc
│   │           │   │   │   ├── _schema_generation_shared.cpython-314.pyc
│   │           │   │   │   ├── _serializers.cpython-314.pyc
│   │           │   │   │   ├── _signature.cpython-314.pyc
│   │           │   │   │   ├── _typing_extra.cpython-314.pyc
│   │           │   │   │   ├── _utils.cpython-314.pyc
│   │           │   │   │   ├── _validate_call.cpython-314.pyc
│   │           │   │   │   └── _validators.cpython-314.pyc
│   │           │   │   ├── _repr.py
│   │           │   │   ├── _schema_gather.py
│   │           │   │   ├── _schema_generation_shared.py
│   │           │   │   ├── _serializers.py
│   │           │   │   ├── _signature.py
│   │           │   │   ├── _typing_extra.py
│   │           │   │   ├── _utils.py
│   │           │   │   ├── _validate_call.py
│   │           │   │   └── _validators.py
│   │           │   ├── json.py
│   │           │   ├── json_schema.py
│   │           │   ├── main.py
│   │           │   ├── _migration.py
│   │           │   ├── mypy.py
│   │           │   ├── networks.py
│   │           │   ├── parse.py
│   │           │   ├── plugin
│   │           │   │   ├── __init__.py
│   │           │   │   ├── _loader.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── _loader.cpython-314.pyc
│   │           │   │   │   └── _schema_validator.cpython-314.pyc
│   │           │   │   └── _schema_validator.py
│   │           │   ├── __pycache__
│   │           │   │   ├── aliases.cpython-314.pyc
│   │           │   │   ├── alias_generators.cpython-314.pyc
│   │           │   │   ├── annotated_handlers.cpython-314.pyc
│   │           │   │   ├── class_validators.cpython-314.pyc
│   │           │   │   ├── color.cpython-314.pyc
│   │           │   │   ├── config.cpython-314.pyc
│   │           │   │   ├── dataclasses.cpython-314.pyc
│   │           │   │   ├── datetime_parse.cpython-314.pyc
│   │           │   │   ├── decorator.cpython-314.pyc
│   │           │   │   ├── env_settings.cpython-314.pyc
│   │           │   │   ├── errors.cpython-314.pyc
│   │           │   │   ├── error_wrappers.cpython-314.pyc
│   │           │   │   ├── fields.cpython-314.pyc
│   │           │   │   ├── functional_serializers.cpython-314.pyc
│   │           │   │   ├── functional_validators.cpython-314.pyc
│   │           │   │   ├── generics.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── json.cpython-314.pyc
│   │           │   │   ├── json_schema.cpython-314.pyc
│   │           │   │   ├── main.cpython-314.pyc
│   │           │   │   ├── _migration.cpython-314.pyc
│   │           │   │   ├── mypy.cpython-314.pyc
│   │           │   │   ├── networks.cpython-314.pyc
│   │           │   │   ├── parse.cpython-314.pyc
│   │           │   │   ├── root_model.cpython-314.pyc
│   │           │   │   ├── schema.cpython-314.pyc
│   │           │   │   ├── tools.cpython-314.pyc
│   │           │   │   ├── type_adapter.cpython-314.pyc
│   │           │   │   ├── types.cpython-314.pyc
│   │           │   │   ├── typing.cpython-314.pyc
│   │           │   │   ├── utils.cpython-314.pyc
│   │           │   │   ├── validate_call_decorator.cpython-314.pyc
│   │           │   │   ├── validators.cpython-314.pyc
│   │           │   │   ├── version.cpython-314.pyc
│   │           │   │   └── warnings.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── root_model.py
│   │           │   ├── schema.py
│   │           │   ├── tools.py
│   │           │   ├── type_adapter.py
│   │           │   ├── types.py
│   │           │   ├── typing.py
│   │           │   ├── utils.py
│   │           │   ├── v1
│   │           │   │   ├── annotated_types.py
│   │           │   │   ├── class_validators.py
│   │           │   │   ├── color.py
│   │           │   │   ├── config.py
│   │           │   │   ├── dataclasses.py
│   │           │   │   ├── datetime_parse.py
│   │           │   │   ├── decorator.py
│   │           │   │   ├── env_settings.py
│   │           │   │   ├── errors.py
│   │           │   │   ├── error_wrappers.py
│   │           │   │   ├── fields.py
│   │           │   │   ├── generics.py
│   │           │   │   ├── _hypothesis_plugin.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── json.py
│   │           │   │   ├── main.py
│   │           │   │   ├── mypy.py
│   │           │   │   ├── networks.py
│   │           │   │   ├── parse.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── annotated_types.cpython-314.pyc
│   │           │   │   │   ├── class_validators.cpython-314.pyc
│   │           │   │   │   ├── color.cpython-314.pyc
│   │           │   │   │   ├── config.cpython-314.pyc
│   │           │   │   │   ├── dataclasses.cpython-314.pyc
│   │           │   │   │   ├── datetime_parse.cpython-314.pyc
│   │           │   │   │   ├── decorator.cpython-314.pyc
│   │           │   │   │   ├── env_settings.cpython-314.pyc
│   │           │   │   │   ├── errors.cpython-314.pyc
│   │           │   │   │   ├── error_wrappers.cpython-314.pyc
│   │           │   │   │   ├── fields.cpython-314.pyc
│   │           │   │   │   ├── generics.cpython-314.pyc
│   │           │   │   │   ├── _hypothesis_plugin.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── json.cpython-314.pyc
│   │           │   │   │   ├── main.cpython-314.pyc
│   │           │   │   │   ├── mypy.cpython-314.pyc
│   │           │   │   │   ├── networks.cpython-314.pyc
│   │           │   │   │   ├── parse.cpython-314.pyc
│   │           │   │   │   ├── schema.cpython-314.pyc
│   │           │   │   │   ├── tools.cpython-314.pyc
│   │           │   │   │   ├── types.cpython-314.pyc
│   │           │   │   │   ├── typing.cpython-314.pyc
│   │           │   │   │   ├── utils.cpython-314.pyc
│   │           │   │   │   ├── validators.cpython-314.pyc
│   │           │   │   │   └── version.cpython-314.pyc
│   │           │   │   ├── py.typed
│   │           │   │   ├── schema.py
│   │           │   │   ├── tools.py
│   │           │   │   ├── types.py
│   │           │   │   ├── typing.py
│   │           │   │   ├── utils.py
│   │           │   │   ├── validators.py
│   │           │   │   └── version.py
│   │           │   ├── validate_call_decorator.py
│   │           │   ├── validators.py
│   │           │   ├── version.py
│   │           │   └── warnings.py
│   │           ├── pydantic-2.12.5.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── pydantic_core
│   │           │   ├── core_schema.py
│   │           │   ├── __init__.py
│   │           │   ├── __pycache__
│   │           │   │   ├── core_schema.cpython-314.pyc
│   │           │   │   └── __init__.cpython-314.pyc
│   │           │   ├── _pydantic_core.cpython-314-x86_64-linux-gnu.so
│   │           │   ├── _pydantic_core.pyi
│   │           │   └── py.typed
│   │           ├── pydantic_core-2.41.5.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── qdrant_client
│   │           │   ├── async_client_base.py
│   │           │   ├── async_qdrant_client.py
│   │           │   ├── async_qdrant_fastembed.py
│   │           │   ├── async_qdrant_remote.py
│   │           │   ├── auth
│   │           │   │   ├── bearer_auth.py
│   │           │   │   ├── __init__.py
│   │           │   │   └── __pycache__
│   │           │   │       ├── bearer_auth.cpython-314.pyc
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── client_base.py
│   │           │   ├── common
│   │           │   │   ├── client_exceptions.py
│   │           │   │   ├── client_warnings.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── client_exceptions.cpython-314.pyc
│   │           │   │   │   ├── client_warnings.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── version_check.cpython-314.pyc
│   │           │   │   └── version_check.py
│   │           │   ├── connection.py
│   │           │   ├── conversions
│   │           │   │   ├── common_types.py
│   │           │   │   ├── conversion.py
│   │           │   │   ├── __init__.py
│   │           │   │   └── __pycache__
│   │           │   │       ├── common_types.cpython-314.pyc
│   │           │   │       ├── conversion.cpython-314.pyc
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── embed
│   │           │   │   ├── builtin_embedder.py
│   │           │   │   ├── common.py
│   │           │   │   ├── embedder.py
│   │           │   │   ├── embed_inspector.py
│   │           │   │   ├── _inspection_cache.py
│   │           │   │   ├── model_embedder.py
│   │           │   │   ├── models.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── builtin_embedder.cpython-314.pyc
│   │           │   │   │   ├── common.cpython-314.pyc
│   │           │   │   │   ├── embedder.cpython-314.pyc
│   │           │   │   │   ├── embed_inspector.cpython-314.pyc
│   │           │   │   │   ├── _inspection_cache.cpython-314.pyc
│   │           │   │   │   ├── model_embedder.cpython-314.pyc
│   │           │   │   │   ├── models.cpython-314.pyc
│   │           │   │   │   ├── schema_parser.cpython-314.pyc
│   │           │   │   │   ├── type_inspector.cpython-314.pyc
│   │           │   │   │   └── utils.cpython-314.pyc
│   │           │   │   ├── schema_parser.py
│   │           │   │   ├── type_inspector.py
│   │           │   │   └── utils.py
│   │           │   ├── fastembed_common.py
│   │           │   ├── grpc
│   │           │   │   ├── collections_pb2_grpc.py
│   │           │   │   ├── collections_pb2.py
│   │           │   │   ├── collections_pb2.pyi
│   │           │   │   ├── collections_service_pb2_grpc.py
│   │           │   │   ├── collections_service_pb2.py
│   │           │   │   ├── collections_service_pb2.pyi
│   │           │   │   ├── __init__.py
│   │           │   │   ├── json_with_int_pb2_grpc.py
│   │           │   │   ├── json_with_int_pb2.py
│   │           │   │   ├── json_with_int_pb2.pyi
│   │           │   │   ├── points_pb2_grpc.py
│   │           │   │   ├── points_pb2.py
│   │           │   │   ├── points_pb2.pyi
│   │           │   │   ├── points_service_pb2_grpc.py
│   │           │   │   ├── points_service_pb2.py
│   │           │   │   ├── points_service_pb2.pyi
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── collections_pb2.cpython-314.pyc
│   │           │   │   │   ├── collections_pb2_grpc.cpython-314.pyc
│   │           │   │   │   ├── collections_service_pb2.cpython-314.pyc
│   │           │   │   │   ├── collections_service_pb2_grpc.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── json_with_int_pb2.cpython-314.pyc
│   │           │   │   │   ├── json_with_int_pb2_grpc.cpython-314.pyc
│   │           │   │   │   ├── points_pb2.cpython-314.pyc
│   │           │   │   │   ├── points_pb2_grpc.cpython-314.pyc
│   │           │   │   │   ├── points_service_pb2.cpython-314.pyc
│   │           │   │   │   ├── points_service_pb2_grpc.cpython-314.pyc
│   │           │   │   │   ├── qdrant_common_pb2.cpython-314.pyc
│   │           │   │   │   ├── qdrant_common_pb2_grpc.cpython-314.pyc
│   │           │   │   │   ├── qdrant_pb2.cpython-314.pyc
│   │           │   │   │   ├── qdrant_pb2_grpc.cpython-314.pyc
│   │           │   │   │   ├── snapshots_service_pb2.cpython-314.pyc
│   │           │   │   │   └── snapshots_service_pb2_grpc.cpython-314.pyc
│   │           │   │   ├── qdrant_common_pb2_grpc.py
│   │           │   │   ├── qdrant_common_pb2.py
│   │           │   │   ├── qdrant_common_pb2.pyi
│   │           │   │   ├── qdrant_pb2_grpc.py
│   │           │   │   ├── qdrant_pb2.py
│   │           │   │   ├── qdrant_pb2.pyi
│   │           │   │   ├── snapshots_service_pb2_grpc.py
│   │           │   │   ├── snapshots_service_pb2.py
│   │           │   │   └── snapshots_service_pb2.pyi
│   │           │   ├── http
│   │           │   │   ├── api
│   │           │   │   │   ├── aliases_api.py
│   │           │   │   │   ├── beta_api.py
│   │           │   │   │   ├── collections_api.py
│   │           │   │   │   ├── distributed_api.py
│   │           │   │   │   ├── indexes_api.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── points_api.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── aliases_api.cpython-314.pyc
│   │           │   │   │   │   ├── beta_api.cpython-314.pyc
│   │           │   │   │   │   ├── collections_api.cpython-314.pyc
│   │           │   │   │   │   ├── distributed_api.cpython-314.pyc
│   │           │   │   │   │   ├── indexes_api.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── points_api.cpython-314.pyc
│   │           │   │   │   │   ├── search_api.cpython-314.pyc
│   │           │   │   │   │   ├── service_api.cpython-314.pyc
│   │           │   │   │   │   └── snapshots_api.cpython-314.pyc
│   │           │   │   │   ├── search_api.py
│   │           │   │   │   ├── service_api.py
│   │           │   │   │   └── snapshots_api.py
│   │           │   │   ├── api_client.py
│   │           │   │   ├── configuration.py
│   │           │   │   ├── exceptions.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── models
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── models.py
│   │           │   │   │   └── __pycache__
│   │           │   │   │       ├── __init__.cpython-314.pyc
│   │           │   │   │       └── models.cpython-314.pyc
│   │           │   │   └── __pycache__
│   │           │   │       ├── api_client.cpython-314.pyc
│   │           │   │       ├── configuration.cpython-314.pyc
│   │           │   │       ├── exceptions.cpython-314.pyc
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── hybrid
│   │           │   │   ├── formula.py
│   │           │   │   ├── fusion.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── formula.cpython-314.pyc
│   │           │   │   │   ├── fusion.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   └── test_reranking.cpython-314.pyc
│   │           │   │   └── test_reranking.py
│   │           │   ├── __init__.py
│   │           │   ├── local
│   │           │   │   ├── async_qdrant_local.py
│   │           │   │   ├── datetime_utils.py
│   │           │   │   ├── distances.py
│   │           │   │   ├── geo.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── json_path_parser.py
│   │           │   │   ├── local_collection.py
│   │           │   │   ├── multi_distances.py
│   │           │   │   ├── order_by.py
│   │           │   │   ├── payload_filters.py
│   │           │   │   ├── payload_value_extractor.py
│   │           │   │   ├── payload_value_setter.py
│   │           │   │   ├── persistence.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── async_qdrant_local.cpython-314.pyc
│   │           │   │   │   ├── datetime_utils.cpython-314.pyc
│   │           │   │   │   ├── distances.cpython-314.pyc
│   │           │   │   │   ├── geo.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── json_path_parser.cpython-314.pyc
│   │           │   │   │   ├── local_collection.cpython-314.pyc
│   │           │   │   │   ├── multi_distances.cpython-314.pyc
│   │           │   │   │   ├── order_by.cpython-314.pyc
│   │           │   │   │   ├── payload_filters.cpython-314.pyc
│   │           │   │   │   ├── payload_value_extractor.cpython-314.pyc
│   │           │   │   │   ├── payload_value_setter.cpython-314.pyc
│   │           │   │   │   ├── persistence.cpython-314.pyc
│   │           │   │   │   ├── qdrant_local.cpython-314.pyc
│   │           │   │   │   ├── sparse.cpython-314.pyc
│   │           │   │   │   └── sparse_distances.cpython-314.pyc
│   │           │   │   ├── qdrant_local.py
│   │           │   │   ├── sparse_distances.py
│   │           │   │   ├── sparse.py
│   │           │   │   └── tests
│   │           │   │       ├── __init__.py
│   │           │   │       ├── __pycache__
│   │           │   │       │   ├── __init__.cpython-314.pyc
│   │           │   │       │   ├── test_datetimes.cpython-314.pyc
│   │           │   │       │   ├── test_distances.cpython-314.pyc
│   │           │   │       │   ├── test_payload_filters.cpython-314.pyc
│   │           │   │       │   ├── test_payload_utils.cpython-314.pyc
│   │           │   │       │   ├── test_referenced_vectors.cpython-314.pyc
│   │           │   │       │   └── test_vectors.cpython-314.pyc
│   │           │   │       ├── test_datetimes.py
│   │           │   │       ├── test_distances.py
│   │           │   │       ├── test_payload_filters.py
│   │           │   │       ├── test_payload_utils.py
│   │           │   │       ├── test_referenced_vectors.py
│   │           │   │       └── test_vectors.py
│   │           │   ├── migrate
│   │           │   │   ├── __init__.py
│   │           │   │   ├── migrate.py
│   │           │   │   └── __pycache__
│   │           │   │       ├── __init__.cpython-314.pyc
│   │           │   │       └── migrate.cpython-314.pyc
│   │           │   ├── models
│   │           │   │   ├── __init__.py
│   │           │   │   └── __pycache__
│   │           │   │       └── __init__.cpython-314.pyc
│   │           │   ├── parallel_processor.py
│   │           │   ├── proto
│   │           │   │   ├── collections.proto
│   │           │   │   ├── collections_service.proto
│   │           │   │   ├── json_with_int.proto
│   │           │   │   ├── points.proto
│   │           │   │   ├── points_service.proto
│   │           │   │   ├── qdrant_common.proto
│   │           │   │   ├── qdrant.proto
│   │           │   │   └── snapshots_service.proto
│   │           │   ├── __pycache__
│   │           │   │   ├── async_client_base.cpython-314.pyc
│   │           │   │   ├── async_qdrant_client.cpython-314.pyc
│   │           │   │   ├── async_qdrant_fastembed.cpython-314.pyc
│   │           │   │   ├── async_qdrant_remote.cpython-314.pyc
│   │           │   │   ├── client_base.cpython-314.pyc
│   │           │   │   ├── connection.cpython-314.pyc
│   │           │   │   ├── fastembed_common.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── parallel_processor.cpython-314.pyc
│   │           │   │   ├── _pydantic_compat.cpython-314.pyc
│   │           │   │   ├── qdrant_client.cpython-314.pyc
│   │           │   │   ├── qdrant_fastembed.cpython-314.pyc
│   │           │   │   └── qdrant_remote.cpython-314.pyc
│   │           │   ├── _pydantic_compat.py
│   │           │   ├── py.typed
│   │           │   ├── qdrant_client.py
│   │           │   ├── qdrant_fastembed.py
│   │           │   ├── qdrant_remote.py
│   │           │   └── uploader
│   │           │       ├── grpc_uploader.py
│   │           │       ├── __init__.py
│   │           │       ├── __pycache__
│   │           │       │   ├── grpc_uploader.cpython-314.pyc
│   │           │       │   ├── __init__.cpython-314.pyc
│   │           │       │   ├── rest_uploader.cpython-314.pyc
│   │           │       │   └── uploader.cpython-314.pyc
│   │           │       ├── rest_uploader.py
│   │           │       └── uploader.py
│   │           ├── qdrant_client-1.17.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── REQUESTED
│   │           │   └── WHEEL
│   │           ├── requests
│   │           │   ├── adapters.py
│   │           │   ├── api.py
│   │           │   ├── auth.py
│   │           │   ├── certs.py
│   │           │   ├── compat.py
│   │           │   ├── cookies.py
│   │           │   ├── exceptions.py
│   │           │   ├── help.py
│   │           │   ├── hooks.py
│   │           │   ├── __init__.py
│   │           │   ├── _internal_utils.py
│   │           │   ├── models.py
│   │           │   ├── packages.py
│   │           │   ├── __pycache__
│   │           │   │   ├── adapters.cpython-314.pyc
│   │           │   │   ├── api.cpython-314.pyc
│   │           │   │   ├── auth.cpython-314.pyc
│   │           │   │   ├── certs.cpython-314.pyc
│   │           │   │   ├── compat.cpython-314.pyc
│   │           │   │   ├── cookies.cpython-314.pyc
│   │           │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   ├── help.cpython-314.pyc
│   │           │   │   ├── hooks.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── _internal_utils.cpython-314.pyc
│   │           │   │   ├── models.cpython-314.pyc
│   │           │   │   ├── packages.cpython-314.pyc
│   │           │   │   ├── sessions.cpython-314.pyc
│   │           │   │   ├── status_codes.cpython-314.pyc
│   │           │   │   ├── structures.cpython-314.pyc
│   │           │   │   ├── utils.cpython-314.pyc
│   │           │   │   └── __version__.cpython-314.pyc
│   │           │   ├── sessions.py
│   │           │   ├── status_codes.py
│   │           │   ├── structures.py
│   │           │   ├── utils.py
│   │           │   └── __version__.py
│   │           ├── requests-2.32.5.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   ├── REQUESTED
│   │           │   ├── top_level.txt
│   │           │   └── WHEEL
│   │           ├── typing_extensions-4.15.0.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── typing_extensions.py
│   │           ├── typing_inspection
│   │           │   ├── __init__.py
│   │           │   ├── introspection.py
│   │           │   ├── __pycache__
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── introspection.cpython-314.pyc
│   │           │   │   └── typing_objects.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── typing_objects.py
│   │           │   └── typing_objects.pyi
│   │           ├── typing_inspection-0.4.2.dist-info
│   │           │   ├── INSTALLER
│   │           │   ├── licenses
│   │           │   │   └── LICENSE
│   │           │   ├── METADATA
│   │           │   ├── RECORD
│   │           │   └── WHEEL
│   │           ├── urllib3
│   │           │   ├── _base_connection.py
│   │           │   ├── _collections.py
│   │           │   ├── connectionpool.py
│   │           │   ├── connection.py
│   │           │   ├── contrib
│   │           │   │   ├── emscripten
│   │           │   │   │   ├── connection.py
│   │           │   │   │   ├── emscripten_fetch_worker.js
│   │           │   │   │   ├── fetch.py
│   │           │   │   │   ├── __init__.py
│   │           │   │   │   ├── __pycache__
│   │           │   │   │   │   ├── connection.cpython-314.pyc
│   │           │   │   │   │   ├── fetch.cpython-314.pyc
│   │           │   │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   │   ├── request.cpython-314.pyc
│   │           │   │   │   │   └── response.cpython-314.pyc
│   │           │   │   │   ├── request.py
│   │           │   │   │   └── response.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── pyopenssl.cpython-314.pyc
│   │           │   │   │   └── socks.cpython-314.pyc
│   │           │   │   ├── pyopenssl.py
│   │           │   │   └── socks.py
│   │           │   ├── exceptions.py
│   │           │   ├── fields.py
│   │           │   ├── filepost.py
│   │           │   ├── http2
│   │           │   │   ├── connection.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── probe.py
│   │           │   │   └── __pycache__
│   │           │   │       ├── connection.cpython-314.pyc
│   │           │   │       ├── __init__.cpython-314.pyc
│   │           │   │       └── probe.cpython-314.pyc
│   │           │   ├── __init__.py
│   │           │   ├── poolmanager.py
│   │           │   ├── __pycache__
│   │           │   │   ├── _base_connection.cpython-314.pyc
│   │           │   │   ├── _collections.cpython-314.pyc
│   │           │   │   ├── connection.cpython-314.pyc
│   │           │   │   ├── connectionpool.cpython-314.pyc
│   │           │   │   ├── exceptions.cpython-314.pyc
│   │           │   │   ├── fields.cpython-314.pyc
│   │           │   │   ├── filepost.cpython-314.pyc
│   │           │   │   ├── __init__.cpython-314.pyc
│   │           │   │   ├── poolmanager.cpython-314.pyc
│   │           │   │   ├── _request_methods.cpython-314.pyc
│   │           │   │   ├── response.cpython-314.pyc
│   │           │   │   └── _version.cpython-314.pyc
│   │           │   ├── py.typed
│   │           │   ├── _request_methods.py
│   │           │   ├── response.py
│   │           │   ├── util
│   │           │   │   ├── connection.py
│   │           │   │   ├── __init__.py
│   │           │   │   ├── proxy.py
│   │           │   │   ├── __pycache__
│   │           │   │   │   ├── connection.cpython-314.pyc
│   │           │   │   │   ├── __init__.cpython-314.pyc
│   │           │   │   │   ├── proxy.cpython-314.pyc
│   │           │   │   │   ├── request.cpython-314.pyc
│   │           │   │   │   ├── response.cpython-314.pyc
│   │           │   │   │   ├── retry.cpython-314.pyc
│   │           │   │   │   ├── ssl_.cpython-314.pyc
│   │           │   │   │   ├── ssl_match_hostname.cpython-314.pyc
│   │           │   │   │   ├── ssltransport.cpython-314.pyc
│   │           │   │   │   ├── timeout.cpython-314.pyc
│   │           │   │   │   ├── url.cpython-314.pyc
│   │           │   │   │   ├── util.cpython-314.pyc
│   │           │   │   │   └── wait.cpython-314.pyc
│   │           │   │   ├── request.py
│   │           │   │   ├── response.py
│   │           │   │   ├── retry.py
│   │           │   │   ├── ssl_match_hostname.py
│   │           │   │   ├── ssl_.py
│   │           │   │   ├── ssltransport.py
│   │           │   │   ├── timeout.py
│   │           │   │   ├── url.py
│   │           │   │   ├── util.py
│   │           │   │   └── wait.py
│   │           │   └── _version.py
│   │           └── urllib3-2.6.3.dist-info
│   │               ├── INSTALLER
│   │               ├── licenses
│   │               │   └── LICENSE.txt
│   │               ├── METADATA
│   │               ├── RECORD
│   │               └── WHEEL
│   ├── lib64 -> lib
│   └── pyvenv.cfg
└── voyage_client.py

641 directories, 3861 files
