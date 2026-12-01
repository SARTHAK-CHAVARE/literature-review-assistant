# Evaluation evidence

## Row 2: Decoding Speculative Decoding / problem

**Claim:** The speedup provided by speculative decoding heavily depends on the choice of the draft model, and the draft model's latency is the key bottleneck in speculative decoding (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> Decoding Speculative Decoding Minghao Yan*, Saurabh Agarwal, Shivaram Venkataraman Department of Computer Sciences University of Wisconsin-Madison Abstract Speculative Decoding is a widely used technique to speed up inference for Large Language Models (LLMs) without sacrificing quality. When performing inference, speculative decoding uses a smaller draft model to generate speculative tokens and then uses the target LLM to verify those draft tokens. The speedup provided by speculative decoding heavily depends on the choice of the draft model. In this work, we perform a detailed study comprising over 350 experiments with LLAMA-65B and OPT-66B using speculative decoding and delineate the factors that affect the performance gain provided by speculative decoding. Our experiments indicate that the performance of speculative decoding depends heavily on the latency of the draft model, and the draft model’s capability in language modeling does not correlate strongly with its performance in speculative decoding. Based on these insights we explore a new design space for draft models and design hardware-efficient draft models for speculative decoding. Our newly designed draft model can provide 111% higher throughput than existing draft models and our approach generalizes further to all LLAMA models (1/2/3.1) and supervised fine-tuned models. 1 Introduction In recent years, Large Language Models (LLMs) have emerged as a cornerstone of modern computational linguistics, offering unprecedent…

---

## Row 3: Decoding Speculative Decoding / method

**Claim:** We explore a new design space for draft models and design hardware-efficient draft models for speculative decoding (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> Decoding Speculative Decoding Minghao Yan*, Saurabh Agarwal, Shivaram Venkataraman Department of Computer Sciences University of Wisconsin-Madison Abstract Speculative Decoding is a widely used technique to speed up inference for Large Language Models (LLMs) without sacrificing quality. When performing inference, speculative decoding uses a smaller draft model to generate speculative tokens and then uses the target LLM to verify those draft tokens. The speedup provided by speculative decoding heavily depends on the choice of the draft model. In this work, we perform a detailed study comprising over 350 experiments with LLAMA-65B and OPT-66B using speculative decoding and delineate the factors that affect the performance gain provided by speculative decoding. Our experiments indicate that the performance of speculative decoding depends heavily on the latency of the draft model, and the draft model’s capability in language modeling does not correlate strongly with its performance in speculative decoding. Based on these insights we explore a new design space for draft models and design hardware-efficient draft models for speculative decoding. Our newly designed draft model can provide 111% higher throughput than existing draft models and our approach generalizes further to all LLAMA models (1/2/3.1) and supervised fine-tuned models. 1 Introduction In recent years, Large Language Models (LLMs) have emerged as a cornerstone of modern computational linguistics, offering unprecedent…

---

## Row 4: Decoding Speculative Decoding / dataset

**Claim:** MMLU, Hellaswag, and Chatbot Arena datasets (p. 4)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [4]):**

> 24 20 16 12 8 4 Number of layers 0.000 0.002 0.004 0.006 0.008 0.010 0.012 Latency (s) Single-step Decoding Latency of various 350M Models (a) In this figure, we fix model parameters to 350M and vary the number of layers and attention heads. As the number of layers decreases from 24 to 4, the number of attention heads increases from 16 to 56 (Table 13 in the Appendix). 24 20 16 12 8 4 Number of layers 0.000 0.002 0.004 0.006 0.008 0.010 0.012 Latency (s) Single-step Decoding Latency vs Layer Depth (b) In this figure, we fix layer width and increase the number of layers. The number of parameters in the model increases from 79M to 350M. 16 20 24 28 32 36 Number of Attention Heads 0.000 0.002 0.004 0.006 0.008 0.010 0.012 Latency (s) Single-step Decoding Latency vs Layer Width (c) In this figure, we fix model depth and increase the number of attention heads in each layer. The number of parameters in the model increases from 350M to 1B. Figure 3: This figure shows microbenchmarks on how model depth and width affect decoding latency. We use the same setup as SpecInfer (Miao et al., 2023), first using the draft model to generate draft tokens and then using the target model to verify the output of the draft model. We set the batch size to 1 and use greedy decoding. For all our experiments, we use 4 Nvidia 80GB A100 GPUs. We perform our experiment on the OPT and LLAMA base models (Zhang et al., 2022; Touvron et al., 2023a) on MMLU (Hendrycks et al., 2020), Hellaswag (Zellers et al., …

---

## Row 5: Decoding Speculative Decoding / result

**Claim:** Our newly designed draft model can provide 111% higher throughput than existing draft models (p. 1)

**Auto-check:** ✔ all numbers found on cited page

**Cited page text (p. [1]):**

> Decoding Speculative Decoding Minghao Yan*, Saurabh Agarwal, Shivaram Venkataraman Department of Computer Sciences University of Wisconsin-Madison Abstract Speculative Decoding is a widely used technique to speed up inference for Large Language Models (LLMs) without sacrificing quality. When performing inference, speculative decoding uses a smaller draft model to generate speculative tokens and then uses the target LLM to verify those draft tokens. The speedup provided by speculative decoding heavily depends on the choice of the draft model. In this work, we perform a detailed study comprising over 350 experiments with LLAMA-65B and OPT-66B using speculative decoding and delineate the factors that affect the performance gain provided by speculative decoding. Our experiments indicate that the performance of speculative decoding depends heavily on the latency of the draft model, and the draft model’s capability in language modeling does not correlate strongly with its performance in speculative decoding. Based on these insights we explore a new design space for draft models and design hardware-efficient draft models for speculative decoding. Our newly designed draft model can provide 111% higher throughput than existing draft models and our approach generalizes further to all LLAMA models (1/2/3.1) and supervised fine-tuned models. 1 Introduction In recent years, Large Language Models (LLMs) have emerged as a cornerstone of modern computational linguistics, offering unprecedent…

---

## Row 6: Decoding Speculative Decoding / limitation

**Claim:** not stated

**Keyword hits in the paper** (judge NS-ok or NS-miss):

> …the pruned models can be used for supervised fine-tuned target models with- out modification and our approach generalizes to state-of-the-art models. Limitations Our work aims to improve the inference efficiency of LLMs by designing better draft models for spec- ulative decoding. One limitation of our work is that we focus on empirically studying the perfor- mance bottleneck and improving lossless…

> … where lossless refers to preserving the target LLM’s output distribution. Broader studies on approximate efficient inference algorithms are left for future work. Acknowledgement We gratefully acknowledge the support of the NSF Diamond project OAC-2311767 (Democratizing Large Neural Network Model Training for Sci- ence). We thank Kangwook Lee for his helpful suggestions during the project. This re…

---

## Row 7: A Practical Investigation of Training-free Relaxed Speculative Decoding / problem

**Claim:** The inherent slowness of generation that arises from the requirement to sequentially produce tokens in autoregressive models, especially in an era of abundant parallel compute resources (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> A Practical Investigation of Training-free Relaxed Speculative Decoding Guoxuan Xia, Luka Ribar, g.xia21@imperial.ac.uk Paul Balanca paulb@graphcore.ai Work done at Graphcore Abstract Speculative decoding accelerates sampling from an autoregressive LLM by using a faster auxiliary model to draft tokens which are then verified in parallel by the LLM. Standard speculative decoding is lossless: its rejection and resampling steps exactly preserve the LLM’s sampling distribution. Recent work argues that relaxing this strict guarantee can yield further speed-ups, controlled capability-speed trade-offs, or even capability gains. We practically investigate training-free relaxed speculative decoding techniques, unify existing approaches within a shared framework, benchmark them on contemporary settings, and distil takeaways and empirical findings for practitioners. Important takeaways include: relaxation can require considerable capability evaluation unlike lossless speculative decoding, and many relaxed approaches rely on a drafter that is a good language model, making them unsuited for lightweight dedicated multi-token-prediction drafters. Code is available at: https://github.com/graphcore-research/relaxed-spec-dec-repro. 1 Introduction Large language models (LLMs) dominate modern applications of machine learning (Sajadieh et al., 2026). Language modelling as a task is itself in turn dominated by autoregressive (AR) models (Vaswani et al., 2017; Brown et al., 2020), i.e. models that …

---

## Row 8: A Practical Investigation of Training-free Relaxed Speculative Decoding / method

**Claim:** Training-free relaxed speculative decoding techniques, including CACTUS, mentored-dec, r-fuzzy, spec-casc-opt, ens, and spec-cont-dec (p. 7)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [7]):**

> method trade capability for more speed improve capability control deviation from p rely on drafter q for generation rejection target dist. πrej α (q, p, x)(v) residual target dist. πres α (v) bonus target dist. πbonus α (v) CACTUS (Hao & Mou, 2026) ✓ (✓) ✓ ( γx if v = x, 1−γx 1−p(x)p(v) otherwise γx = min{p(x) + p 2αp(x)(1 −p(x)), 1} same as rej. p(v) mentored-dec β = 1 (Tran-Thien, 2023) ✓ ✓ min{p(v)/(1 −α), 1} p(v) p(v) r-fuzzy (Holsman et al., 2025) ✓ ✓ ✓ ( q(v) if Div(p, q) < α, p(v) otherwise same as rej. p(v) spec-casc-opt (Narasimhan et al., 2025) ✓ (✓) ✓ ( q(v) if maxu q(u) ≥maxu p(u) −α TV(p, q), p(v) otherwise same as rej. p(v) ens (Wang et al., 2026) ✓ (✓) ✓ ✓ αq(v) + (1 −α)p(v) same as rej. p(v) spec-cont-dec (Yuan et al., 2024) ✓ softmax[zπ](v) zπ(v) = zp(v) + α[zp(v) −zq(v)] if v ∈Mtop-p/k otherwise −∞ Mtop-p/k is the set of logits within the top-p/top-k mask same as rej. same as rej. Table 2: Taxonomy of relaxed spec-dec methods and narratives within our framework from Algorithm 2. ✓indicates when an idea that is explicitly part of the paper narrative, whilst (✓) indicates when an idea is suggested implicitly. which boosts πrej(x) and thus acceptance similarly to CACTUS (compare Eq. (9) with γx from Eq. (8)) and then uses p for residual sampling after rejection rather than a relaxed target. The narrative in Tran-Thien (2023) is also very explicitly about controlling deviation from p and maximising acceptance. Thus, mentored-dec is an algorithm that very much be…

---

## Row 9: A Practical Investigation of Training-free Relaxed Speculative Decoding / dataset

**Claim:** GPQA (Rein et al., 2024), AIME24 (p. 12)

**Auto-check:** ✔ all numbers found on cited page

**Cited page text (p. [12]):**

> 1.0 1.5 2.0 −12.5 −10.0 −7.5 −5.0 −2.5 0.0 Δ score (pp) CACTUS 1.0 1.5 2.0 −40 −30 −20 −10 0 r-fuzzy 1.0 1.5 2.0 −12.5 −10.0 −7.5 −5.0 −2.5 0.0 ens 1.0 1.5 2.0 −40 −30 −20 −10 0 spec-casc-opt 1.0 1.5 2.0 −1 0 1 2 3 4 spec-cont-dec length-adjusted speed-up Qwen3.5 MTP+27B, Ndraft = 10, crel = 0.2 AR strict spec-dec AIME24 GPQA Figure 6: Relaxation hyperparameters do not reliably generalise between evaluation tasks. Comparing AIME24 and GPQA with the same relaxation values, it is clear that the calibration of α is considerably different, e.g. the smallest relaxation of α = 0.1 for CACTUS leads to considerably more capability loss in percentage points on AIME24 than GPQA. MTP drafters leans into the guarantees of strict spec-dec as a crux to disregard general language modelling and focus on faster drafting, whilst only needing to maintain short-range ¯laccept under strict rejection. Fig. 4 and Tab. 3 show that the MTP drafter even has higher strict speed-up than Qwen3 0.6B, but worse relaxed trade-offs. As such, although existing methods for relaxed spec-dec are not strictly invalid, they are unsuited for many mainstream drafters. spec-cont-dec can improve capability at the cost of speed-up. The narrative of this approach, and thus its empirical behaviour, is different to other relaxed spec-dec methods. Fig. 4 shows that spec-cont-dec is able to trade-off speed-up for better capability. It meaningfully improves on AIME24 when the drafter is weak, matching the original intuition …

---

## Row 10: A Practical Investigation of Training-free Relaxed Speculative Decoding / result

**Claim:** spec-cont-dec is empirically shown to offer an alternative trade-off where generative speed-up can be sacrificed for (potentially) better task capability (p. 12)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [12]):**

> 1.0 1.5 2.0 −12.5 −10.0 −7.5 −5.0 −2.5 0.0 Δ score (pp) CACTUS 1.0 1.5 2.0 −40 −30 −20 −10 0 r-fuzzy 1.0 1.5 2.0 −12.5 −10.0 −7.5 −5.0 −2.5 0.0 ens 1.0 1.5 2.0 −40 −30 −20 −10 0 spec-casc-opt 1.0 1.5 2.0 −1 0 1 2 3 4 spec-cont-dec length-adjusted speed-up Qwen3.5 MTP+27B, Ndraft = 10, crel = 0.2 AR strict spec-dec AIME24 GPQA Figure 6: Relaxation hyperparameters do not reliably generalise between evaluation tasks. Comparing AIME24 and GPQA with the same relaxation values, it is clear that the calibration of α is considerably different, e.g. the smallest relaxation of α = 0.1 for CACTUS leads to considerably more capability loss in percentage points on AIME24 than GPQA. MTP drafters leans into the guarantees of strict spec-dec as a crux to disregard general language modelling and focus on faster drafting, whilst only needing to maintain short-range ¯laccept under strict rejection. Fig. 4 and Tab. 3 show that the MTP drafter even has higher strict speed-up than Qwen3 0.6B, but worse relaxed trade-offs. As such, although existing methods for relaxed spec-dec are not strictly invalid, they are unsuited for many mainstream drafters. spec-cont-dec can improve capability at the cost of speed-up. The narrative of this approach, and thus its empirical behaviour, is different to other relaxed spec-dec methods. Fig. 4 shows that spec-cont-dec is able to trade-off speed-up for better capability. It meaningfully improves on AIME24 when the drafter is weak, matching the original intuition …

---

## Row 11: A Practical Investigation of Training-free Relaxed Speculative Decoding / limitation

**Claim:** The generalisation of relaxation parameter α over tasks, and the calibration of α can be quite different between tasks (p. 22)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [22]):**

> Rendered prompt contents: User. Solve the following math problem efficiently and clearly. The last line of your response should be of the following format: 'Therefore, the final answer is: $\boxed{ANSWER}$. I hope it is correct' (without quotes) where ANSWER is just the final number or expression that solves the problem. Think step by step before answering. Question. Every morning Aya goes for a 9-kilometer-long walk and stops at a coffee shop afterwards. When she walks at a constant speed of s kilometers per hour, the walk takes her 4 hours, including t minutes spent in the coffee shop. When she walks s + 2 kilometers per hour, the walk takes her 2 hours and 24 minutes, including t minutes spent in the coffee shop. Suppose Aya walks at s + 1 2 kilometers per hour. Find the number of minutes the walk takes her, including the t minutes spent in the coffee shop. GPQA Diamond (GPQA). GPQA (Rein et al., 2024) evaluates graduate-level STEM scientific reasoning in a multiple-choice format. The questions are written for domain experts in biology, physics and chemistry, so the task is meant to probe expert-level scientific knowledge rather than general STEM familiarity. We use the 198-question Diamond split after applying a fixed answer-choice shuffle following the EleutherAI evaluation protocol, with 6 final repeats per problem for each reported condition; each plotted data point therefore uses 1,188 model queries (198 × 6). The prompt is zero-shot chain-of-thought with a forced fin…

---

## Row 12: Online Speculative Decoding / problem

**Claim:** ⚠ unverified: The efficacy of speculative decoding can be limited due to the low predictive accuracy of the draft model, particularly when faced with diverse text inputs and a significant capability gap between the draft and target models.

**Auto-check:** no page cited, so look in the PDF or mark ?

---

## Row 13: Online Speculative Decoding / method

**Claim:** ⚠ unverified: Online speculative decoding, which continuously updates the draft model on observed user query data, adapting to query distribution to mitigate the shifts between the training distribution of the draft model and the query distribution.

**Auto-check:** no page cited, so look in the PDF or mark ?

---

## Row 14: Online Speculative Decoding / dataset

**Claim:** not stated

**Keyword hits in the paper** (judge NS-ok or NS-miss):

> …that corresponds with the query’s domain (§ 4.3). • OSD demonstrates a significant improvement in token ac- ceptance rate, by up to 10-65% on diverse datasets, which translates into a 1.4-2.1× reduction in latency. OSD can be combined with existing methods that construct static draft models and match the accuracy achieved if all query data were available beforehand (§ 5). 2. Related Work Speculati…

---

## Row 15: Online Speculative Decoding / result

**Claim:** ⚠ unverified: A substantial increase in the token acceptance rate by 0.1 to 0.65, bringing 1.42× to 2.17× latency reduction.

**Auto-check:** no page cited, so look in the PDF or mark ?

---

## Row 16: Online Speculative Decoding / limitation

**Claim:** not stated

**Keyword hits in the paper** (judge NS-ok or NS-miss):

> …rformed when compared to forward KL. The optimal distance measurement or sam- pling method varies depending on the task and model, and we leave it to future work to find the best combination. 5.2. Online Evaluation Online Learning. First, we evaluate the effectiveness of OSD by addressing two questions: (1) Does the online algorithm increase the token acceptance rate? And is this enhancement compa…

---

## Row 17: Speculative Speculative Decoding / problem

**Claim:** Autoregressive decoding is bottlenecked by its sequential nature (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> Speculative Speculative Decoding Tanishq Kumar1,* Tri Dao2,3 Avner May3 1Department of Computer Science, Stanford University 2Department of Computer Science, Princeton University 3Together AI Abstract Autoregressive decoding is bottlenecked by its sequential nature. Speculative decoding has become a standard way to accelerate inference by using a fast draft model to predict upcoming tokens from a slower target model, and then verifying them in parallel with a single target model forward pass. However, speculative decoding itself relies on a sequential dependence between speculation and verification. We introduce speculative speculative decoding (SSD) to parallelize these operations. While a verification is ongoing, the draft model predicts likely verification outcomes and prepares speculations pre-emptively for them. If the actual verification outcome is in the predicted set, a speculation can be returned immediately, eliminating drafting overhead entirely. We identify three key challenges presented by speculative speculative decoding, and suggest principled methods to solve each. The result is Saguaro, an optimized SSD algorithm. Our implementation is on average 30% faster than the strongest speculative decoding baselines and up to 5x faster than autoregressive decoding with open source inference engines. 1 Introduction Modern AI demands fast inference. Yet standard language model decoding generates single tokens sequentially, failing to leverage the massive parallel computa…

---

## Row 18: Speculative Speculative Decoding / method

**Claim:** Speculative Speculative Decoding (SSD) uses a fast draft model to predict likely verification outcomes and prepares speculations pre-emptively for them (p. 2)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [2]):**

> Predict & Speculate Speculate Verify Speculate Verify Draft Target Successful Prediction! Target Draft Draft Figure 1: (Left) Ordinary speculative decoding (SD) requires the verifier to wait idly for the draft to speculate. (Center) In our algorithm, speculation runs on a separate device (1×H100) in parallel with verification; the draft precomputes speculations for many possible verification outcomes and returns the speculated tokens immediately if one occurs. (Right) End-to-end performance of SSD, SD, and autoregressive (AR) decoding averaged over four datasets spanning math, code and chat, for Llama-3.1-70B on TP=4 H100s, batch size 1, greedy decoding, Llama-3.2-1B draft model. There are three main challenges in optimizing SSD algorithms. First, the draft model must correctly anticipate the verification outcome, which includes not just how many speculated tokens were accepted, but which bonus token was sampled. Second, we identify a subtle trade-off between the acceptance rate of the speculator and how well it is able to predict verification outcomes, which must be navigated carefully to maximize speedups. Third, any SSD algorithm must have a fallback strategy to handle failed attempts at predicting verification outcomes correctly. At large batch sizes and temperatures, these failures happen increasingly often and na¨ıvely speculating just-intime negates the benefits of asynchrony. We present Saguaro, an optimized SSD algorithm that incorporates targeted optimizations for e…

---

## Row 19: Speculative Speculative Decoding / dataset

**Claim:** HumanEval, Alpaca, GSM8K, UltraFeedback (p. 33)

**Auto-check:** ✔ all numbers found on cited page

**Cited page text (p. [33]):**

> B.2 Experimental Design Datasets. We take 128 prompts from each dataset and sample 512 decoding tokens for each. We use vanilla sampling (not top-p or top-k). We measure decoding throughput, excluding prefill. All experiments are done on a single node of NVIDIA H100s, though we only use TP=4 (AR, SD) or 5 (SSD) GPUs at once. Baselines. We compare to the two most widely used open-source inference engines: vLLM (v0.16.0) and SGLang (v0.5.9), with autoregressive, standalone speculative decoding, and EAGLE3. All baselines use tensor parallelism across 4×H100 80GB GPUs with greedy decoding, radix caching disabled, and a single concurrent request (batch size 1) unless otherwise specified. For speculative decoding, we use Llama-3.2-1B-Instruct as the draft model for Llama-3.1-70B-Instruct and Qwen3-0.6B for Qwen3-32B, proposing 5 draft tokens per step. We evaluate on 512 prompts drawn equally from HumanEval, Alpaca, GSM8K, and UltraFeedback, generating 512 tokens per prompt. Though SSD outperforms tree-based methods like EAGLE-3, it can be combined with these methods—see Appendix E. Our implementation of vanilla speculative decoding has speed comparable to that of vLLM and SGLang confirming it is a strong baseline. B.3 Numerical Results Model Dataset AR tok/s SD tok/s SSD tok/s SSD/SD SSD/AR Llama-3.1-Instruct 70B/1B HumanEval 54.7 176 283 1.60× 5.17× Ultrafeedback 54.7 138 215 1.55× 3.93× Alpaca 54.7 145 224 1.55× 4.10× GSM8k 54.7 188 301 1.60× 5.50× Average 54.7 161.8 255.8 1.58× …

---

## Row 20: Speculative Speculative Decoding / result

**Claim:** SSD is on average 30% faster than the strongest speculative decoding baselines and up to 5x faster than autoregressive generation (p. 16)

**Auto-check:** ✔ all numbers found on cited page

**Cited page text (p. [16]):**

> We attain almost a 5x speedup on average compared to our autoregressive baseline, and are on average 30% faster than the strongest speculative decoding baselines, establishing a new state of the art. Though speculative decoding algorithms are designed to trade off compute for lower latency, we show in Figure 7 (right) that SSD pushes the Pareto frontier across both latency and throughput, with the biggest gains at lower batch sizes. This means that SSD does not just improve the best possible decoding speed, but is also more compute efficient per device. HumanEvalUltraFB Alpaca GSM8k Average 0 50 100 150 200 250 300 350 Decode tok/s 5.3× 4.0× 4.1× 5.6× 4.8× Llama3 Decode Throughput 50 100 150 200 250 Latency 1 (tok/s per sequence) 0 100 200 300 400 500 Decode tok/s/GPU b=1 b=1 b=1 b=2 b=2 b=2 b=4 b=4 b=4 b=8 b=8 b=8 b=16 b=16 b=16 Throughput-Latency Pareto Frontier AR SD SSD AR (Ours) SD (Ours) SSD (Ours) SGLang (SD) SGLang (EAGLE-3) Figure 7: (Left) End-to-end decoding speed comparison of SSD compared to SD and standard autoregressive decoding on Llama-3.1-Instruct 70B across four datasets. (Right) SSD improves the throughput-latency Pareto frontier. 6 Conclusion and Limitations Speculative decoding trades compute for latency, but drafting and verification remain synchronous. We introduce speculative speculative decoding (SSD), which parallelizes even this sequential dependence. We derive performance bounds, study each component of the design space, and distill our findings i…

---

## Row 21: Speculative Speculative Decoding / limitation

**Claim:** SSD can be combined with other methods, but its sequential dependence between drafting and verification can be a bottleneck (p. 35)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [35]):**

> verification). This is O(BKV ) bits of information. All communications are device to device over NCCL via NVLink, which is fast enough that communications are not a bottleneck in practice. D Extended Related Work SSD is complementary to other lines of work that accelerate LLM inference through orthogonal means: hardware-aware algorithms like FlashAttention (Dao et al., 2022), KV-cache management and paging (Kwon et al., 2023; Zhang et al., 2023; Hooper et al., 2024), sparse or approximate attention (Beltagy et al., 2020; Zaheer et al., 2020), and multi-token or tree-based draft methods (Cai et al., 2024; Fu et al., 2024). SSD targets a different bottleneck—the sequential dependence between drafting and verification—and can in principle be combined with any of these. E Combining SSD with SD Variants EAGLE-3. EAGLE-3 (Li et al., 2025b) improves the acceptance rate α by training the draft to condition on target activations extracted during the previous round’s verification. When target activations are unavailable mid-speculation, the draft conditions on its own activations as a surrogate, with acceptance degrading slowly as more self-generated activations are used. This is entirely compatible with SSD, with one nuance: since the SSD draft begins speculating round T+1 pre-emptively, it does not yet have target activations from round T (unlike standard EAGLE-3, which waits for them). With lookahead K, the draft thus conditions on up to 2K self-generated tokens, lowering acceptance…

---

## Row 22: Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation / problem

**Claim:** AR decoding's poor inference efficiency due to its low level of parallelism (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation Heming Xia1,2∗† Tao Ge4† Peiyi Wang1,3 Si-Qing Chen4 Furu Wei4 Zhifang Sui1,3 1National Key Laboratory for Multimedia Information Processing, Peking University 2School of Software & Microelectronics, Peking University 3School of Computer Science, Peking University 4Microsoft Research Asia {xiaheming,szf}@pku.edu.cn; wangpeiyi9979@gmail.com {tage,fuwei}@microsoft.com Abstract We propose Speculative Decoding (SpecDec), for the first time ever1, to formally study exploiting the idea of speculative execution to accelerate autoregressive (AR) decoding. Speculative Decoding has two innovations: SpecDrafter – an independent model specially optimized for efficient and accurate drafting – and Spec-Verification – a reliable method for verifying the drafted tokens efficiently in the decoding paradigm. Experimental results on various seq2seq tasks including machine translation and abstractive summarization show our approach can achieve around 5× speedup for the popular Transformer architectures with comparable generation quality to beam search decoding, refreshing the impression that the draft-then-verify paradigm introduces only 1.4×∼2× speedup. In addition to the remarkable speedup, we also demonstrate 3 additional advantages of SpecDec, revealing its practical value for accelerating generative models in real-world applications. Our models and codes are available at https://github.com/ hemingkx/S…

---

## Row 23: Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation / method

**Claim:** Speculative Decoding (SpecDec), which has two innovations: SpecDrafter – an independent model specially optimized for efficient and accurate drafting – and Spec-Verification – a reliable method for verifying the drafted tokens efficiently in the decoding paradigm (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation Heming Xia1,2∗† Tao Ge4† Peiyi Wang1,3 Si-Qing Chen4 Furu Wei4 Zhifang Sui1,3 1National Key Laboratory for Multimedia Information Processing, Peking University 2School of Software & Microelectronics, Peking University 3School of Computer Science, Peking University 4Microsoft Research Asia {xiaheming,szf}@pku.edu.cn; wangpeiyi9979@gmail.com {tage,fuwei}@microsoft.com Abstract We propose Speculative Decoding (SpecDec), for the first time ever1, to formally study exploiting the idea of speculative execution to accelerate autoregressive (AR) decoding. Speculative Decoding has two innovations: SpecDrafter – an independent model specially optimized for efficient and accurate drafting – and Spec-Verification – a reliable method for verifying the drafted tokens efficiently in the decoding paradigm. Experimental results on various seq2seq tasks including machine translation and abstractive summarization show our approach can achieve around 5× speedup for the popular Transformer architectures with comparable generation quality to beam search decoding, refreshing the impression that the draft-then-verify paradigm introduces only 1.4×∼2× speedup. In addition to the remarkable speedup, we also demonstrate 3 additional advantages of SpecDec, revealing its practical value for accelerating generative models in real-world applications. Our models and codes are available at https://github.com/ hemingkx/S…

---

## Row 24: Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation / dataset

**Claim:** WMT14 EN→DE, WMT16 EN→RO, newstest-13, newstest-14, newsdev2016, newstest2016 (p. 5)

**Auto-check:** ✔ all numbers found on cited page

**Cited page text (p. [5]):**

> 3.2 Spec-Verification As introduced in Section 2, the vanilla verification strategy of preliminary studies only accepts the drafted tokens that match the top-1 result of the AR model, which guarantees that the decoding results are identical to AR greedy decoding. However, the top-1 results are not necessarily better than the drafted tokens, especially when the paradigm is equipped with a high-quality drafter. Therefore, the strict verification criterion (i.e., top-1 matching) will result in many good drafted tokens being discarded just because they are different from the top-1 result of the AR model, which limits the speedup of the paradigm. To make better use of the drafting results, we propose an advanced verification strategy named Spec-Verification, which is illustrated in Figure 4. Instead of the rigid matching requirement shown in Eq (2), Spec-Verification relaxes the criterion to trust the drafting results more, by only requiring the drafted tokens to fall in top-β candidates with a tolerable (log-likelihood) score gap τ (away from the top-1 result). Formally, it will accept the i-th drafted token eyj+i if all previous i −1 tokens are accepted, and Eq (8) and (9) are both true: log P(eyj+i|△; θAR) ≥log P(ˆy(β) j+i|△; θAR), (8) log P(ˆy(1) j+i|△; θAR) −log P(eyj+i|△; θAR) ≤τ, (9) △= ˆy≤j, eyj+1···j+i−1, x, (10) where log P(ˆy(β) j+i|△; θAR) is the top-β ranked result’s log-likelihood score by the AR model. 4 Experiments 4.1 Experimental Settings Datasets and Evaluation …

---

## Row 25: Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation / result

**Claim:** SpecDec achieves around 5× speedup for the popular Transformer architectures with comparable generation quality to beam search decoding (p. 1)

**Auto-check:** ✔ all numbers found on cited page

**Cited page text (p. [1]):**

> Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation Heming Xia1,2∗† Tao Ge4† Peiyi Wang1,3 Si-Qing Chen4 Furu Wei4 Zhifang Sui1,3 1National Key Laboratory for Multimedia Information Processing, Peking University 2School of Software & Microelectronics, Peking University 3School of Computer Science, Peking University 4Microsoft Research Asia {xiaheming,szf}@pku.edu.cn; wangpeiyi9979@gmail.com {tage,fuwei}@microsoft.com Abstract We propose Speculative Decoding (SpecDec), for the first time ever1, to formally study exploiting the idea of speculative execution to accelerate autoregressive (AR) decoding. Speculative Decoding has two innovations: SpecDrafter – an independent model specially optimized for efficient and accurate drafting – and Spec-Verification – a reliable method for verifying the drafted tokens efficiently in the decoding paradigm. Experimental results on various seq2seq tasks including machine translation and abstractive summarization show our approach can achieve around 5× speedup for the popular Transformer architectures with comparable generation quality to beam search decoding, refreshing the impression that the draft-then-verify paradigm introduces only 1.4×∼2× speedup. In addition to the remarkable speedup, we also demonstrate 3 additional advantages of SpecDec, revealing its practical value for accelerating generative models in real-world applications. Our models and codes are available at https://github.com/ hemingkx/S…

---

## Row 26: Speculative Decoding: Exploiting Speculative Execution for Accelerating Seq2seq Generation / limitation

**Claim:** not stated

**Keyword hits in the paper** (judge NS-ok or NS-miss):

> … 2018) and Aggressive Decod- ing (Sun et al., 2021) tend to lack in-depth inves- tigation of this paradigm. Their modest speedup (i.e., 1.4×∼2.0×) or limitation to certain seq2seq tasks like Grammatical Error Correction (GEC) has caused this paradigm to be underestimated, result- ing in it not receiving much attention and remaining dormant for years. To fully exploit the draft-then-verify paradigm…

---

## Row 27: RASD: Retrieval-Augmented Speculative Decoding / problem

**Claim:** model-based speculative decoding frequently becomes less effective in out-of-domain scenarios and has a low upper limit on acceptance length during the verification step (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> RASD: Retrieval-Augmented Speculative Decoding Guofeng Quan Wenfeng Feng Chuzhan Hao Guochao Jiang Yuewei Zhang Hao Wang 1Alibaba Cloud, Alibaba Group {quanguofeng.qgf,wenfeng.fwf,hao.hcz,anyue.jgc,liyou.zyw}@alibaba-inc.com cashenry@126.com Abstract Speculative decoding accelerates inference in large language models (LLMs) by generating draft tokens for target model verification. Current approaches for obtaining draft tokens rely on lightweight draft models or additional model structures to generate draft tokens and retrieve context from databases. Due to the draft model’s small size and limited training data, model-based speculative decoding frequently becomes less effective in out-of-domain scenarios. Additionally, the time cost of the drafting phase results in a low upper limit on acceptance length during the verification step, limiting overall efficiency. This paper proposes RASD (Retrieval-Augmented Speculative Decoding), which adopts retrieval methods to enhance model-based speculative decoding. We introduce tree pruning and tree fusion to achieve this. Specifically, we develop a pruning method based on the draft model’s probability distribution to construct the optimal retrieval tree. Second, we employ the longest prefix matching algorithm to merge the tree generated by the draft model with the retrieval tree, resulting in a unified tree for verification. Experimental results demonstrate that RASD achieves state-of-the-art inference acceleration across tasks such as D…

---

## Row 28: RASD: Retrieval-Augmented Speculative Decoding / method

**Claim:** RASD (Retrieval-Augmented Speculative Decoding) employs tree pruning and tree fusion to enhance model-based speculative decoding (p. 2)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [2]):**

> decoding, which is a train-free method (Saxena, 2023; He et al., 2024). Here, a retrieval library pre-defines tokens to follow the suffix of the current content as draft tokens. This approach is fast and eliminates the need for additional model training. Although it is generally less effective than generation-based methods, it performs well in specific knowledge-intensive scenarios. In draft model-based speculative decoding, the acceptance rate of draft tokens hinges on the draft model’s capabilities. However, these models typically have simple structures with limited parameters, which restricts their ability to effectively retain training data. Typically, a draft model is trained on a general dataset to perform well in common scenarios, such as the ShareGPT dataset. As a result, in specific scenarios, the draft model’s token acceptance rate tends to be low. This issue arises because the draft model lacks capabilities for outof-domain scenarios. There has been work on improving the generalizability of the draft model through feature-level supervision, which closes the representation gap between the draft model and the target model without requiring large amounts of data (Li et al., 2024b; Du et al., 2024). However, we have evaluated these methods on our domain datasets and discover that the draft model still does not perform well in the specific downstream domain after our test of business data. Moreover, generating the draft token sequence requires multiple forward passes th…

---

## Row 29: RASD: Retrieval-Augmented Speculative Decoding / dataset

**Claim:** HumanEval, CNN/Daily Mail, MultiFieldQA, Qasper, DPR, MedQA (p. 6)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [6]):**

> HumanEval CNN/DM MultiFieldQA Qasper DPR model method SR τ SR τ SR τ SR τ SR τ Temperature = 0 Q 14B PLD 1.49 0.55 1.59 0.70 1.98 1.60 1.62 1.58 1.57 0.70 EAGLE2 2.84 3.10 2.23 2.41 1.65 1.73 1.48 1.83 2.39 2.60 RASD(PLD) 2.98 3.44 2.31 2.68 2.10 2.78 1.66 2.58 2.43 2.92 L 8B PLD 1.38 0.51 1.34 0.53 1.90 1.39 1.46 1.04 1.55 0.75 EAGLE2 2.76 3.37 2.15 2.51 1.68 2.28 1.52 2.36 2.37 2.97 RASD(PLD) 2.79 3.55 2.21 2.72 1.98 2.86 1.59 2.84 2.44 3.38 Temperature = 1 Q 14B PLD 1.53 0.58 1.42 0.49 1.72 1.25 1.54 1.53 1.74 0.59 EAGLE2 2.73 3.09 1.95 2.03 1.56 1.61 1.39 1.76 2.40 2.36 RASD(PLD) 3.00 3.39 1.98 2.17 1.93 2.29 1.60 2.48 2.49 2.63 L 8B PLD 1.32 0.45 1.37 0.43 1.81 1.45 1.53 0.95 1.42 0.65 EAGLE2 2.57 3.38 2.04 2.26 1.60 2.35 1.53 2.61 2.19 2.76 RASD(PLD) 2.59 3.48 2.13 2.42 1.82 2.88 1.66 3.16 2.24 3.11 Table 1: The speedup performance of our proposed RASD with PLD retrieval method and baselines in different datasets. We test on Qwen2.5-14B and LLaMA3-instruct-8B with temperatures of generation 0 and 1. The best results among all methods are in bolded. the approach of SpecInfer (Miao et al., 2023). 4 Experiments 4.1 Models and Tasks To evaluate the effectiveness of RASD in accelerating large language models, we use EAGLE2 as our draft model and conduct a series of experiments with two different target models across various tasks. We tested RASD on the LLaMA3Instruct-8B (Dubey et al., 2024) and Qwen2.5Instruct-14B (Yang et al., 2024) models to assess its acceleration capabil…

---

## Row 30: RASD: Retrieval-Augmented Speculative Decoding / result

**Claim:** RASD achieves state-of-the-art inference acceleration across tasks and exhibits strong scalability (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> RASD: Retrieval-Augmented Speculative Decoding Guofeng Quan Wenfeng Feng Chuzhan Hao Guochao Jiang Yuewei Zhang Hao Wang 1Alibaba Cloud, Alibaba Group {quanguofeng.qgf,wenfeng.fwf,hao.hcz,anyue.jgc,liyou.zyw}@alibaba-inc.com cashenry@126.com Abstract Speculative decoding accelerates inference in large language models (LLMs) by generating draft tokens for target model verification. Current approaches for obtaining draft tokens rely on lightweight draft models or additional model structures to generate draft tokens and retrieve context from databases. Due to the draft model’s small size and limited training data, model-based speculative decoding frequently becomes less effective in out-of-domain scenarios. Additionally, the time cost of the drafting phase results in a low upper limit on acceptance length during the verification step, limiting overall efficiency. This paper proposes RASD (Retrieval-Augmented Speculative Decoding), which adopts retrieval methods to enhance model-based speculative decoding. We introduce tree pruning and tree fusion to achieve this. Specifically, we develop a pruning method based on the draft model’s probability distribution to construct the optimal retrieval tree. Second, we employ the longest prefix matching algorithm to merge the tree generated by the draft model with the retrieval tree, resulting in a unified tree for verification. Experimental results demonstrate that RASD achieves state-of-the-art inference acceleration across tasks such as D…

---

## Row 31: RASD: Retrieval-Augmented Speculative Decoding / limitation

**Claim:** not stated

**Keyword hits in the paper** (judge NS-ok or NS-miss):

> …eval tree, creating a final combined tree for verification. Experiments have proven that our method is effective and exhibits strong scala- bility. 7 Limitations Based on our experiments and conclusions, we conclude some limitations of our work as follows: • In our experiments, we only performed the draft model generation and retrieval process serially. parallelism of the two processes is not cons…

---

## Row 32: Secure Speculative Decoding for Large Language Models / problem

**Claim:** Speculative decoding accelerates inference for a large language model by first using a smaller model to generate candidate tokens and then verifying them with the target model for acceptance or rejection, but its security implications are largely unexplored (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> ARTIFACT EVALUATED AVAILABLE ARTIFACT EVALUATED FUNCTIONAL ARTIFACT EVALUATED REPRODUCED Secure Speculative Decoding for Large Language Models Yichi Zhang1, Zhiqi Wang1, Neil Zhenqiang Gong2, Yuchen Yang1 1The Pennsylvania State University, 2Duke University {yichi.zhang, zhiqi.wang, yuchen.yang}@psu.edu, neil.gong@duke.edu Abstract—Speculative decoding accelerates inference for a large language model (LLM), referred to as the target model, by first using a smaller model, referred to as the draft model, to generate candidate tokens and then verifying them with the target model for acceptance or rejection. Prior studies primarily focused on the efficiency-utility trade-off of speculative decoding, e.g., lossy speculative decoding, leaving its security implications largely unexplored. In this work, we bridge this gap by providing the first systematic study of the security implications of speculative decoding. Through a large-scale measurement study, we reveal a pronounced security-utility asymmetry: across a wide range of lossy speculative decoding methods, improvements in inference efficiency come at a disproportionately high cost to security, with attack success rates for jailbreak and prompt injection attacks increasing much faster than utility degrades. We then propose SECURESD, a new theory-guided speculative decoding method that enhances security while maintaining efficiency and utility. Specifically, our theoretical analysis reveals that security degradation primarily ori…

---

## Row 33: Secure Speculative Decoding for Large Language Models / method

**Claim:** SECURESD, a new theory-guided speculative decoding method that enhances security while maintaining efficiency and utility (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> ARTIFACT EVALUATED AVAILABLE ARTIFACT EVALUATED FUNCTIONAL ARTIFACT EVALUATED REPRODUCED Secure Speculative Decoding for Large Language Models Yichi Zhang1, Zhiqi Wang1, Neil Zhenqiang Gong2, Yuchen Yang1 1The Pennsylvania State University, 2Duke University {yichi.zhang, zhiqi.wang, yuchen.yang}@psu.edu, neil.gong@duke.edu Abstract—Speculative decoding accelerates inference for a large language model (LLM), referred to as the target model, by first using a smaller model, referred to as the draft model, to generate candidate tokens and then verifying them with the target model for acceptance or rejection. Prior studies primarily focused on the efficiency-utility trade-off of speculative decoding, e.g., lossy speculative decoding, leaving its security implications largely unexplored. In this work, we bridge this gap by providing the first systematic study of the security implications of speculative decoding. Through a large-scale measurement study, we reveal a pronounced security-utility asymmetry: across a wide range of lossy speculative decoding methods, improvements in inference efficiency come at a disproportionately high cost to security, with attack success rates for jailbreak and prompt injection attacks increasing much faster than utility degrades. We then propose SECURESD, a new theory-guided speculative decoding method that enhances security while maintaining efficiency and utility. Specifically, our theoretical analysis reveals that security degradation primarily ori…

---

## Row 34: Secure Speculative Decoding for Large Language Models / dataset

**Claim:** GSM8K, HumanEval (p. 28)

**Auto-check:** ✔ all numbers found on cited page

**Cited page text (p. [28]):**

> 0.0 0.2 0.4 0.6̂ It Jailbreak (security) Prompt Injection (security) 0 0.5 1 Generation progress 0.0 0.2 0.4 0.6̂ It GSM8K (utility) 0 0.5 1 Generation progress HumanEval (utility) Figure 3: Positional Task Sensitivity. ˆIt measures the task sensitivity to tokens at different positions. Security benchmarks show early concentrated ˆIt, while utility benchmarks show a more uniform distribution across generation. For security benchmarks, It is mostly concentrated in the early generated tokens, whereas for utility benchmarks, It is more evenly distributed across the generation process. This difference arises because utility-oriented tasks, such as math and coding, often require step-by-step reasoning, where correctness depends on maintaining accuracy throughout the entire generation. In contrast, performance on security benchmarks is more strongly determined by the model’s early response behavior, such as whether it gives a safe or unsafe initial response and whether the generation is hijacked toward unintended content. Takeaway 6. Proposition 1 and the following empirical analysis suggest that the performance degradation is mainly controlled by ηt · TVt · It. On security tasks, both the distributional deviation and task sensitivity are concentrated in the first few tokens. This system-level result for drafttarget model pairs aligns with prior findings on early-token sensitivity in single-model safety [46], [47]. Therefore, using smaller ηt at early positions can substantially mi…

---

## Row 35: Secure Speculative Decoding for Large Language Models / result

**Claim:** SECURESD significantly improves security while preserving efficiency and utility compared to existing speculative decoding methods (p. 1)

**Auto-check:** no numbers to check, so compare the meaning

**Cited page text (p. [1]):**

> ARTIFACT EVALUATED AVAILABLE ARTIFACT EVALUATED FUNCTIONAL ARTIFACT EVALUATED REPRODUCED Secure Speculative Decoding for Large Language Models Yichi Zhang1, Zhiqi Wang1, Neil Zhenqiang Gong2, Yuchen Yang1 1The Pennsylvania State University, 2Duke University {yichi.zhang, zhiqi.wang, yuchen.yang}@psu.edu, neil.gong@duke.edu Abstract—Speculative decoding accelerates inference for a large language model (LLM), referred to as the target model, by first using a smaller model, referred to as the draft model, to generate candidate tokens and then verifying them with the target model for acceptance or rejection. Prior studies primarily focused on the efficiency-utility trade-off of speculative decoding, e.g., lossy speculative decoding, leaving its security implications largely unexplored. In this work, we bridge this gap by providing the first systematic study of the security implications of speculative decoding. Through a large-scale measurement study, we reveal a pronounced security-utility asymmetry: across a wide range of lossy speculative decoding methods, improvements in inference efficiency come at a disproportionately high cost to security, with attack success rates for jailbreak and prompt injection attacks increasing much faster than utility degrades. We then propose SECURESD, a new theory-guided speculative decoding method that enhances security while maintaining efficiency and utility. Specifically, our theoretical analysis reveals that security degradation primarily ori…

---

## Row 36: Secure Speculative Decoding for Large Language Models / limitation

**Claim:** not stated

**Keyword hits in the paper** (judge NS-ok or NS-miss):

> …s mitigation benefits under this defense- aware attack. We acknowledge that evaluating more diverse adaptive strategies is an important direction for future work. …

---
