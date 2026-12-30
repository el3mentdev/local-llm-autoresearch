# rtx4090 configuration index

| Arm | Engine | Weights | Notes |
|---|---|---|---|
| t_xs_n6 | llama.cpp v0.9.0 | RVN IQ4_XS | n-max 6 + ngram-simple. |
| t_f16_n6 | llama.cpp v0.9.0 | RVN IQ4_XS | + F16 KV 64k. |
| t_xs_n6_prob | llama.cpp v0.9.0 | RVN IQ4_XS | + probabilistic. |
| t_f16_n6_prob | llama.cpp v0.9.0 | RVN IQ4_XS | + F16 KV + probabilistic. |
| t_f16_n8_prob | llama.cpp v0.9.0 | RVN IQ4_XS | F16 + probabilistic, n-max 8. |
| t_iq3m_n6 | llama.cpp v0.9.0 | RVN IQ3_M | n-max 6. |
| t_q4_n4 | llama.cpp v0.9.0 | RVN Q4_K_M | n-max 4 + ngram-simple (stands in for the old profile). |
| t_f16_n6_t05 | llama.cpp v0.9.0 | RVN IQ4_XS | F16 + probabilistic at temp 0.5. Temp 0.5. |
| t_xs_n6_again | llama.cpp v0.9.0 | RVN IQ4_XS | Repeat. |
| t_cinf_k7 | Cinference 4090 | stock .ninfer v3 | MTP 7. |
| u_i3m_f16_prob_n6 | llama.cpp v0.9.0 | RVN IQ3_M | F16 + probabilistic, n-max 6. |
| u_i3m_f16_prob_n7 | llama.cpp v0.9.0 | RVN IQ3_M | n-max 7. |
| u_i3m_f16_prob_n8 | llama.cpp v0.9.0 | RVN IQ3_M | n-max 8. |
| u_i3xxs_f16_prob_n6 | llama.cpp v0.9.0 | RVN IQ3_XXS | F16 + probabilistic, n-max 6 (ungated). |
| u_q3km_f16_prob_n6 | llama.cpp v0.9.0 | RVN Q3_K_M | F16 + probabilistic, n-max 6. |
| u_xs_f16_prob_n7 | llama.cpp v0.9.0 | RVN IQ4_XS | F16 + probabilistic, n-max 7. |
| u_xs_f16_prob_n6_again | llama.cpp v0.9.0 | RVN IQ4_XS | Leader repeat. |
| v_ref | llama.cpp v0.9.0 | RVN IQ4_XS | Reference: F16 64k + probabilistic + n-max 6 + ngram-simple. |
| v_master | llama.cpp master 954de24 | RVN IQ4_XS | Same flags. |
| v_q2mix | llama.cpp v0.9.0 | RVN IQ4_XS | Q2_K_S-MIX drafter. |
| v_q2k | llama.cpp v0.9.0 | RVN IQ4_XS | Q2_K drafter. |
| v_q2mix_n8 | llama.cpp v0.9.0 | RVN IQ4_XS | Q2 MIX drafter, n-max 8. |
| v_dflashonly | llama.cpp v0.9.0 | RVN IQ4_XS | No ngram-simple. |
| v_k4v | llama.cpp v0.9.0 | RVN IQ4_XS | ngram-map-k4v instead of simple. |
| v_poll100 | llama.cpp v0.9.0 | RVN IQ4_XS | --poll 100. |
| v_nobackendsamp | llama.cpp v0.9.0 | RVN IQ4_XS | Draft backend sampling off. |
| v_draftub64 | llama.cpp v0.9.0 | RVN IQ4_XS | --spec-draft-n-ubatch 64 (saves about 1 GB). |
| v_nmin2 | llama.cpp v0.9.0 | RVN IQ4_XS | --spec-draft-n-min 2. |
| v_c32k | llama.cpp v0.9.0 | RVN IQ4_XS | 32k context. |
| v_ref_again | llama.cpp v0.9.0 | RVN IQ4_XS | Reference repeat. |
| w_ref | llama.cpp v0.9.0 | RVN IQ4_XS | Reference. |
| w_ref_greedy | llama.cpp v0.9.0 | RVN IQ4_XS | Reference, temp 0. Temp 0.0. |
| w_mmq1 | llama.cpp + MMQ patch | RVN IQ4_XS | GGML_CUDA_MMVQ_MAX_BATCH=1. |
| w_mmq2 | llama.cpp + MMQ patch | RVN IQ4_XS | =2. |
| w_mmq4 | llama.cpp + MMQ patch | RVN IQ4_XS | =4. |
| w_z_tree_greedy | verify-tree engine | stock .ninfer v3 | 15-draft tree, temp 0, 32k. Temp 0.0. |
| w_z_tree_t1 | verify-tree engine | stock .ninfer v3 | 15-draft tree, temp 1.0, 32k. |
| w_z_tree_t1_64k | verify-tree engine | stock .ninfer v3 | Same at 64k. |
| w_z_notree_t1 | verify-tree engine | stock .ninfer v3 | No tree, 7 drafts. |
| w_ref_again | llama.cpp v0.9.0 | RVN IQ4_XS | Reference repeat. |
| x_d15 | verify-tree engine | stock .ninfer v3 | 15-draft tree, 64k. |
| x_d15_knobs | verify-tree engine | stock .ninfer v3 | All engine knobs on (two-level head off). |
| x_d15_tt125 | verify-tree engine | stock .ninfer v3 | NINFER_TREE_TEMPERATURE=1.25. |
| x_d15_again | verify-tree engine | stock .ninfer v3 | Repeat. |
| z_rvn | verify-tree engine | RVN .ninfer (converted) | 15-draft tree, 98k. Previous recipe (display on). |
| r1_ref | verify-tree engine | RVN .ninfer | R2 reference (display on). |
| r1_vi8 | verify-tree engine | RVN .ninfer | NINFER_KV_VI8=1 (INT8 V plane). |
| r1_chunked | verify-tree engine | RVN .ninfer | NINFER_GDN_CHUNKED_RECORD=1. |
| r1_convepi | verify-tree engine | RVN .ninfer | NINFER_CONV_EPILOGUE=1 (bit-exact). |
| r1_rowsplit | verify-tree engine | RVN .ninfer | NINFER_ATTN_ROWSPLIT=3 (bit-exact). |
| r1_vi8_rowsplit | verify-tree engine | RVN .ninfer | KV_VI8 + ATTN_ROWSPLIT=3. |
| r1_l2 | verify-tree engine | RVN .ninfer | All NINFER_L2_FILL* sizes (bit-exact). |
| r1_propscr | verify-tree engine | RVN .ninfer | NINFER_PROPOSAL_SCREEN=3 + SCREEN_TILED (drafter only). |
| r1_dconvq4 | verify-tree engine | RVN .ninfer | NINFER_DRAFT_CONV_Q4=1 (drafter only). |
| r1_ls8 | verify-tree engine | RVN .ninfer | NINFER_LS8=1 (8-bit group scales, changes weights). |
| r1_tt175 | verify-tree engine | RVN .ninfer | NINFER_TREE_TEMPERATURE=1.75. |
| r1_tt20 | verify-tree engine | RVN .ninfer | Tree temperature 2.0. |
| r1_tt25 | verify-tree engine | RVN .ninfer | Tree temperature 2.5. |
| r1_ref2 | verify-tree engine | RVN .ninfer | R2 reference repeat (display on). |
| r2_ref_dpmson | verify-tree engine | RVN .ninfer | Reference, display on. |
| r2_ref_dpmsoff | verify-tree engine | RVN .ninfer | Reference, display OFF (hyprctl dpms off). |
| r2_exact3 | verify-tree engine | RVN .ninfer | CONV_EPILOGUE + ATTN_ROWSPLIT=3 + L2 fills (bit-exact stack). |
| r2_gdnf16_chunked | verify-tree engine | RVN .ninfer | NINFER_GDN_STATE_F16=1 + GDN_CHUNKED_RECORD=1 (F16 alone fails at startup). |
| r2_tt175 | verify-tree engine | RVN .ninfer | Tree temperature 1.75. |
| r2_tt160 | verify-tree engine | RVN .ninfer | Tree temperature 1.6. |
| r2_tt175_exact3 | verify-tree engine | RVN .ninfer | Tree 1.75 + bit-exact stack. |
| r2_ref_dpmsoff2 | verify-tree engine | RVN .ninfer | Reference, display off, repeat. |
| r2_ref_dpmson2 | verify-tree engine | RVN .ninfer | Reference, display on, repeat. |
| r3_ref | verify-tree engine | RVN .ninfer | Reference, 4 seeds. |
| r3_f16c | verify-tree engine | RVN .ninfer | F16 GDN state + chunked record, 4 seeds. |
| r3_tt175 | verify-tree engine | RVN .ninfer | Tree 1.75, 4 seeds (0/48 hashes match ref). |
| r3_f16c_tt175 | verify-tree engine | RVN .ninfer | F16c + tree 1.75, 4 seeds. |
| r3_ref2 | verify-tree engine | RVN .ninfer | Reference repeat, 4 seeds (48/48 hashes identical). |
| r6_ref | verify-tree engine | RVN .ninfer | Reference, 4 seeds. |
| r6_bias_m010 | verify-tree engine | RVN .ninfer | NINFER_TREE_STEP_BIAS -0.10 every step (shallower tree). |
| r6_bias_m025 | verify-tree engine | RVN .ninfer | Step bias -0.25. |
| r6_bias_p010 | verify-tree engine | RVN .ninfer | Step bias +0.10 (deeper tree). |
| r6_bias_m050 | verify-tree engine | RVN .ninfer | Step bias -0.50. |
| r6_vis | verify-tree engine | RVN+stock vision .ninfer | Vision container, served without --vision (text path bit-identical to ref). |
| r6_ref2 | verify-tree engine | RVN .ninfer | Reference repeat. |
| r7_vis_on | verify-tree engine | RVN+stock vision .ninfer | Vision container with --vision (705 MiB free at 98k). |
| r7_ref | verify-tree engine | RVN .ninfer | Reference, 4 seeds. |
| r8_vis | verify-tree engine | RVN+stock vision .ninfer | Vision, --vision, default shortlist (round-8 reference). |
| r8_mix05 | verify-tree engine | RVN+stock vision .ninfer mix05 | Proposal shortlist re-ranked by target outputs (Zedong mix05.counts). |
| r8_mix05_f16c | verify-tree engine | RVN+stock vision .ninfer mix05 | mix05 + F16 GDN state + chunked record. |
| r8_vis2 | verify-tree engine | RVN+stock vision .ninfer | Round-8 reference repeat. |
