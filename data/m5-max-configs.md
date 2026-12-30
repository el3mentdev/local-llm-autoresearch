# m5-max configuration index

| Arm | Engine | Weights | Notes |
|---|---|---|---|
| f_base_current | mlx-serve 26.10.2-pre.1 | uncensored 4-bit mlx pack | Already-running server, lazy-loaded, MTP adaptive (depth 6). |
| f_base_current_t0 | mlx-serve 26.10.2-pre.1 | uncensored 4-bit mlx pack | Same, temp 0. Temp 0.0. |
| f_ref | mlx-serve 26.10.2-pre.1 | uncensored 4-bit mlx pack | Fresh start, defaults. |
| f_new | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Defaults. |
| f_new_d4 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-max-depth 4. |
| f_new_d8 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-max-depth 8. |
| f_new_d3pin | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | MTP depth pinned to 3. |
| f_new_nopld | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --no-pld. |
| f_new_plegpu | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --ple-gpu (n-gram table on GPU). |
| f_new_kv8 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --kv-quant 8. |
| f_new_again | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Repeat. |
| f_ref_again | mlx-serve 26.10.2-pre.1 | uncensored 4-bit mlx pack | Repeat at round end (shows thermal drift). |
| g_dflash | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --no-mtp --drafter incoai DFlash2: drafter loaded but never used (stock mlx-serve refuses for qwen4_exp). |
| g_dflash_b8 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Same, block 8. |
| g_dflash_b16 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Same, block 16. |
| g_dflash_b4 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Same, block 4. |
| g_mtp_tokenv3 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-tokenv3 0.95 (lossy). |
| g_new_ref | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference. |
| h_mlx_ref | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference before llama.cpp arms. |
| h_llama_ar | llama.cpp Metal cf659f2 | uncensored i1-IQ4_XS GGUF | No speculation. |
| h_llama_dfl_n4 | llama.cpp Metal cf659f2 | uncensored i1-IQ4_XS GGUF | DFlash2 Q8 drafter, n-max 4, probabilistic. |
| h_llama_dfl_n5 | llama.cpp Metal cf659f2 | uncensored i1-IQ4_XS GGUF | n-max 5, probabilistic. |
| h_llama_dfl_n7 | llama.cpp Metal cf659f2 | uncensored i1-IQ4_XS GGUF | n-max 7, probabilistic. |
| h_llama_dfl_n4_greedy | llama.cpp Metal cf659f2 | uncensored i1-IQ4_XS GGUF | n-max 4, greedy drafting. |
| h_mlx_tokenv3 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-tokenv3 0.95. |
| h_mlx_ref_again | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference after. |
| k_ref | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (start). |
| k_tokenv3_090 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-tokenv3 0.90. |
| k_tokenv3_095 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-tokenv3 0.95. |
| k_tokenv3_098 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-tokenv3 0.98. |
| k_ref_mid | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (middle). |
| k_typical02 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-typical 0.2. |
| k_typical02_gt | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-typical 0.2 --mtp-greedy-tail (loops reported in issue #831). |
| k_headkv8 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --kv-quant 8 --mtp-head-kv-quant. |
| k_tokenv3_095_d3 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | tokenv3 0.95 + depth pinned 3. |
| k_ref_end | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (end). |
| m_ref | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference. |
| m_typical01 | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | --mtp-typical 0.1. |
| m_ref_end | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (end). |
| x_ref | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (EXL3 round). |
| x_branch_mlx4 | mlx-serve qwen38-exl3-full (cab5c2c1) + turboexl3 c7ce66c | uncensored 4-bit mlx pack | David Tai's EXL3 branch on the current 4-bit pack (engine change only). |
| x_exl3_405 | mlx-serve qwen38-exl3-full (cab5c2c1) + turboexl3 c7ce66c | uncensored EXL3 4.05 (Lygodactylus, repacked) | turboexl3 plugin, exact MTP. Layer 0 experts are 5-bit. Converter patched for mixed widths. |
| x_ref_end | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (end). |
| x3_ref | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (3.05 round). |
| x_exl3_305 | mlx-serve qwen38-exl3-full (cab5c2c1) + turboexl3 c7ce66c | uncensored EXL3 3.05 (Lygodactylus, repacked) | turboexl3 plugin, exact MTP. Layer 0 experts are 4-bit. |
| x3_ref_end | mlx-serve 26.11.2 | uncensored 4-bit mlx pack | Reference (end). |
