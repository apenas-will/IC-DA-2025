# Fair QML-vs-classical benchmarking and statistical comparison of classifiers under small-sample subject-level CV

Scope: justification of the experimental and statistical design for comparing quantum kernel SVMs (fidelity and projected kernels, IQP/ZZ feature maps) and data re-uploading VQCs against classical counterparts, on about 50–65 subjects per binary task with 5-fold × 10-repetition subject-level CV. Notes compiled 2026-12-01.

Conventions: "UNVERIFIED" means I could not read the primary text in this session; the claim comes from memory or a secondary record and must be checked before citing. Equations are copied from the primary PDFs (text extracted with pdftotext) or arXiv HTML. Equation and section numbers refer to the arXiv version unless stated otherwise. "Inference" bullets are my own reasoning, not claims made by the source.

## Search log (PRISMA-inspired)

- **Engines/sources:** arXiv (abs, HTML and PDF via export.arxiv.org and arxiv.org/pdf), JMLR open PDFs (jmlr.org), NeurIPS proceedings (papers.nips.cc), ICML 2004 proceedings (icml.cc), University of Waikato Research Commons (accepted manuscript), Oregon State author page (Dietterich), author page (Combrisson), baycomp ReadTheDocs and GitHub source, and a web search engine (WebSearch) used only to confirm venues and DOIs.
- **Search strings used:** "Thanasilp Exponential concentration in quantum kernel methods Nature Communications 15 5200"; "Canatar Bandwidth enables generalization in quantum kernel models Transactions on Machine Learning Research"; "Landman Thabet Classically approximating variational quantum machine learning with random Fourier features ICLR 2023"; "Bouckaert Frank 2004 Evaluating the replicability of significance tests corrected repeated k-fold cv test"; "Dietterich 1998 Approximate statistical tests 5x2cv McNemar"; "Combrisson Jerbi 2015 Exceeding chance level by chance binomial threshold"; "DeLong 1988 Biometrics comparing areas under correlated ROC curves"; "Saeb 2017 GigaScience need to approximate the use-case subject-wise cross-validation"; "Field Welsh 2007 Bootstrapping clustered data". Direct retrieval by known arXiv id/DOI for the other named papers.
- **Records screened:** 41 (the 31 named or directly needed primary papers or docs, plus 10 candidate secondary pages from search results).
- **Included (primary text read in full or in the relevant sections):** 30. Bowles+24 (arXiv HTML, two passes); Thanasilp+24; Shaydulin & Wild 22; Canatar+23; Huang+21; Havlíček+19; Schuld, Sweke & Meyer 21; Pérez-Salinas+20; Landman+23; Schreiber+23; Sweke+25; McClean+18; Cerezo+21; Larocca+25; Schuld & Killoran 22; Nadeau & Bengio (NIPS 1999 conference version); Bouckaert & Frank 04 (accepted manuscript); Bouckaert 04 (ICML); Benavoli+17; baycomp docs and source; Demšar 06; Dietterich 98 (author PDF); Ojala & Garriga 10; Phipson & Smyth 10 (arXiv reprint); Varoquaux 18 (arXiv preprint); Bates, Hastie & Tibshirani 24 (arXiv); Combrisson & Jerbi 15 (author PDF). Abstract plus journal reference only: Slattery+23, Gentinetta+24, Hubregtsen+22, Bengio & Grandvalet 04.
- **Included as bibliographic record only, primary text not accessed (claims marked UNVERIFIED):** Nadeau & Bengio 2003 journal version (Springer paywall, so the correction formula was verified from the NIPS 1999 version plus restatements in Bouckaert & Frank 04 and Benavoli+17); DeLong+88 (JSTOR paywall); Holm 79; Benjamini & Hochberg 95; Saeb+17; Field & Welsh 07; Corani & Benavoli 15; Benavoli, Corani & Mangili 16 (seen only in a reference list).
- **Excluded (with reasons):** Discover Magazine/Neuroskeptic summary of Combrisson & Jerbi (secondary; primary obtained); NIMH MVPA slide deck (secondary, informal); Scribd copy of a Bouckaert paper (unofficial copy; Waikato manuscript used instead); Hugging Face, scispace and aminer mirrors (duplicates); a 2026 arXiv review of non-variational quantum kernels (secondary, outside named scope); MedCalc and Stata DeLong pages (software docs, secondary).
- **Known limitations:** Nature/Springer/JSTOR pages redirected to authentication, so journal-version section and equation numbers may differ from the arXiv numbers given here. pdftotext output of the NIPS 1999 Nadeau–Bengio paper was partly garbled by OCR, but the structure of the correction is unambiguous and matches two independent restatements.

---

## A1. Bowles, Ahmed & Schuld (2024), "Better than classical? The subtle art of benchmarking quantum machine learning models"

### Takeaway
On 160 small synthetic and downscaled datasets with careful grid-search tuning, out-of-the-box classical models (SVC with an RBF kernel, MLP, CNN) systematically beat 12 popular quantum models. Removing entanglement often left performance unchanged or better. The paper's core methodological advice is to tune baselines as carefully as quantum models, avoid positivity bias, and run non-invasive "de-quantumization" ablations (separable or classically simulable variants) as controls.

### Cited Findings
- **Citation:** J. Bowles, S. Ahmed, M. Schuld, arXiv:2403.07059 [quant-ph] (v2). Code: GitHub `XanaduAI/qml-benchmarks` (built on PennyLane). I found no journal reference on arXiv at the time of access. — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Quantum models (12):** QNNs CircuitCentricClassifier, DataReuploadingClassifier, DressedQuantumCircuitClassifier, IQPVariationalClassifier, QuantumBoltzmannMachine, QuantumMetricLearner and TreeTensorClassifier; kernel methods IQPKernelClassifier, ProjectedQuantumKernelClassifier and QuantumKitchenSinks; convolutional QuanvolutionalNeuralNetwork and WeiNet (§II.2). — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Classical models:** baselines MLPClassifier, SVC (Gaussian kernel) and a Flax CNN. Quantum-inspired, classically simulable controls: SeparableVariationalClassifier (no entangling gates, no non-product measurements) and SeparableKernelClassifier (non-entangling angle-embedding kernel) (§II.2.4). — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Data:** 6 generation procedures giving 10 benchmarks and 160 datasets: linearly separable (d = 2–20); bars & stripes (4×4 to 32×32); downscaled MNIST (PCA d = 2–20; a 250-point subsample for kernels); hidden manifold (d = 2–20, m = 6) and "diff" variants; two curves and "diff" variants; hyperplanes diff (§III). The largest circuit had 18 qubits, with up to 24 h per 5-fold CV on a 10-core, 40 GB node (§I fn. 3, §II.4). — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Tuning protocol:** full grid search in scikit-learn, "the default five-fold cross-validation, using the accuracy score" (§IV). Convergence for QNNs: stop when the loss stopped changing significantly over 200 updates. Batch size 32. Angle-embedding inputs were scaled to [−π/2, π/2] (§II.3). — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Grids (Appendix):**
  - IQPKernelClassifier: repeats ∈ {1, 5, 10}; C ∈ {0.1, 1, 10, 100}.
  - ProjectedQuantumKernel: trotter_steps ∈ {1, 3, 5}; C ∈ {0.1, 1, 10, 100}; t ∈ {0.01, 0.1, 1.0}; gamma_factor ∈ {0.1, 1, 10}. That is 108 settings, or 540 fits per dataset.
  - DataReuploadingClassifier: learning_rate ∈ {0.001, 0.01, 0.1}; n_layers ∈ {1, 5, 10, 15}; observable_type ∈ {single, half, full}.
  - SVC: C ∈ {0.1, 1, 10, 100}; gamma ∈ {0.001, 0.01, 0.1, 1}.
  - MLP: learning_rate ∈ {0.001, 0.01, 0.1}; hidden_layer_sizes ∈ {(100,), (10,10,10,10), (50,10,5)}; alpha ∈ {0.01, 0.001, 0.0001}; max_iter = 3000.
  - SeparableKernelClassifier: L ∈ {1, 3, 5, 10}; C ∈ {0.1, 1, 10, 100}.
  — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **IQP kernel definition used:** k(x, x') = tr[ρ(x)ρ(x')] = |⟨0|V†(x)V(x')|0⟩|². V(x) is PennyLane's IQPEmbedding, and the kernel is estimated as the probability of |0⟩ after V†(x)V(x'). — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Projected quantum kernel used:** n = d + 1 qubits, random single-qubit rotations, then L layers of ∏_j exp(−i (t/L) x_j (X_jX_{j+1} + Y_jY_{j+1} + Z_jZ_{j+1})). The kernel is k = exp(−γ Σ_{k=1}^{n} Σ_{P∈{X,Y,Z}} (tr[Pρ_k(x_i)] − tr[Pρ_k(x_j)])²). The default bandwidth is γ₀ = 1/(Var(φ)·d), which gamma_factor rescales. — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Data re-uploading model used:** each layer applies U(x∘ω + θ) with U(φ) = e^{iZφ₁/2} e^{iYφ₂/2} e^{iZφ₃/2}, where ω (input scaling) and θ are trainable. Loss per point: ℓ = Σ_j (α_j⁰F_j⁰ − (1 − y_i))² + (α_j¹F_j¹ − y_i)², where F are fidelities to |0⟩ and |1⟩. — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Main result:** "the out-of-the-box classical models systematically outperform the quantum models" (§V.1). SVC was best on 4 of 7 kernel benchmarks, and QuantumKitchenSinks was consistently the worst kernel model. Amplitude-encoding models (CircuitCentric, TreeTensor) were at the bottom. No systematic overfitting was found, and no quantum advantage grew with task difficulty (§V.2). — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Entanglement:** the abstract states that "removing entanglement from a quantum model often results in as good or better performance". SeparableKernelClassifier ranked second among kernel methods, behind SVC (§V.3). In the MNIST-PCA ablation (Fig. 13), DressedQuantumCircuit lost nothing without entanglement, while DataReuploading (and partly QuantumBoltzmannMachine) did worse. — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Data re-uploading ablation (§VI.2):** trainable input rescaling and the trainable embedding mattered most. The special cost function mattered little. — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Kernel shapes (§VI.3):** in 2D most quantum kernels had a radial, Gaussian-like shape. In 10D only ProjectedQuantumKernel resembled the SVC Gram matrix. For PQK, a smaller evolution time t improved accuracy (§IV). — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Linear benchmark (§VI.5):** angle-embedded models appear to have an inductive bias toward periodic decision boundaries, which may conflict with linear boundaries in higher dimensions. — [arXiv HTML](https://arxiv.org/html/2403.07059)
- **Lessons:**
  - "Does my quantum model beat classical ML?" cannot be answered numerically; ask narrow, well-defined questions (§I.1).
  - Positivity bias: reporting only the best of many quantum candidates can reverse rankings (§I.1, Fig. 3).
  - Hyperparameters strongly affect rankings (Fig. 7).
  - Conclusion: "The single most effective remedy is scientific rigour in the methodological design of studies". A standard experiment should "remove 'quantumness' from a model in a non-invasive manner and test if the results hold". Other routes to classical tractability include Clifford-only gates and low-bond-dimension MPS simulation.
  — [arXiv HTML](https://arxiv.org/html/2403.07059)

### Inferences
- Our design should include separable (non-entangling) versions of the IQP/ZZ kernel and the re-uploading VQC as controls. Otherwise any quantum-vs-classical gap cannot be attributed to entanglement.
- Every model, quantum or classical, should get a tuning grid of comparable size, tuned with the same inner-CV protocol and metric. Reporting only the best quantum configuration out of many is exactly the positivity bias Bowles et al. warn about.
- Bowles et al. tuned with a single (non-nested) 5-fold CV and ran on synthetic data with hundreds of points. With 50–65 subjects, nested CV is needed so that the selection step does not inflate the reported score (see B-section on Varoquaux and Bates).

### Gaps
- The arXiv HTML was read in two passes, but the per-model accuracy tables and IQP-specific results were not extracted, so I give no numeric accuracies for individual quantum models.

---

## A2. Thanasilp, Wang, Cerezo & Holmes (2024), "Exponential concentration in quantum kernel methods"

### Takeaway
Fidelity and projected quantum kernels can concentrate exponentially in the number of qubits n. There are four sources: embedding expressivity, global measurement (fidelity kernel only), entanglement (projected kernel), and noise. With a polynomial shot budget the estimated Gram matrix becomes either the identity (Loschmidt echo) or a data-independent random matrix (SWAP test), so test predictions no longer depend on the training data. More data does not help; only more shots or a better embedding does.

### Cited Findings
- **Citation:** S. Thanasilp, S. Wang, M. Cerezo, Z. Holmes, Nature Communications 15, 5200 (2024), DOI 10.1038/s41467-024-49287-w; arXiv:2208.11060 (v2, Apr 2024). — [arXiv](https://arxiv.org/abs/2208.11060); venue and DOI confirmed via [OSTI/PMC records](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11189509/)
- **Kernel definitions:** fidelity kernel κ^FQ(x, x') = Tr[ρ(x)ρ(x')] (Eq. 3). Projected kernel κ^PQ(x, x') = exp(−γ Σ_{k=1}^{n} ‖ρ_k(x) − ρ_k(x')‖₂²) (Eq. 4), where ρ_k is the reduced state on qubit k and ‖·‖₂ is the Schatten 2-norm. Here ρ(x) = U(x)ρ₀U†(x) (Eq. 2). — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Definition 1 (exponential concentration):**
  - Deterministic: |X(α) − μ| ≤ β ∈ O(1/bⁿ) (Eq. 9).
  - Probabilistic: Pr_α[|X(α) − μ| ≥ δ] ≤ β/δ², with β ∈ O(1/bⁿ) and b > 1 (Eq. 10).
  - Diagnosed via Var_α[X(α)] ∈ O(1/bⁿ) (Eq. 11). For kernels, α = {x, x'} ranges over pairs of inputs.
  — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Shot noise, Loschmidt echo:** "Proposition 1": with N ∈ O(poly(n)) shots and an exponentially concentrated fidelity kernel, Pr[K̂ = 𝟙] ≥ 1 − δ', δ' ∈ O(c⁻ⁿ) (Eq. 13). Mechanism: the all-zero outcome is scored +1 and all else 0, so P(no all-zero outcome in N shots) = (1 − μ)^N ≈ 1 − Nμ. — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Shot noise, SWAP test:** outcomes are +1 with probability p₊ = 1/2 + κ^FQ/2. "Proposition 2": with polynomial shots, K̂ is statistically indistinguishable from a matrix with unit diagonal and off-diagonal entries (1/N)Σ λ̃_m, where λ̃_m = ±1 with equal probability (Eq. 14). — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Corollary 1 (kernel ridge regression):** Loschmidt echo gives test predictions equal to 0 with high probability. SWAP test gives parameters indistinguishable from a_rand = (K̂_N^(rand) − λ𝟙)⁻¹ y (Eq. 16), i.e., data-independent. Training error can still be small because labels are "cooked" into the fit. Authors: "generalization cannot be improved by training on more input data points but rather by increasing the number of measurement shots (or using a more appropriate embedding)" (§III). — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Theorem 1 (expressivity):** Pr_{x,x'}[|κ − E κ| ≥ δ] ≤ G_n(ε_Ux)/δ² (Eq. 20), where ε_Ux = ‖A_Ux(ρ₀)‖₁ measures distance from a 2-design (Eqs. 18–19).
  - Fidelity kernel: G_n = β_Haar + ε(ε + 2√β_Haar), with β_Haar = 1/(2^{n−1}(2ⁿ + 1)) (Eq. 21).
  - Projected kernel: G_n = 4γn(β̃_Haar + ε), with β̃_Haar = 3/(2^{n+1} + 2) (Eq. 22).
  "higher embedding expressivity leads to greater quantum kernel concentration". — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Theorem 2 / Corollary 2 (entanglement, projected kernel):** 1 − κ^PQ(x, x') ≤ (2 ln 2) γ Γ_s(x, x') (Eq. 23). If all training states obey a volume law, 1 − κ^PQ ∈ O(n2⁻ⁿ) (Eq. 25). "when using projected kernels, highly entangling encodings should be avoided". Fidelity kernels with pure states are not affected in this way. — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Proposition 3 (global measurement, fidelity kernel):** even a product embedding of single-qubit R_y rotations, with x_k i.i.d. uniform on [−π, π], gives Pr[|κ^FQ − 1/2ⁿ| ≥ δ] ≤ (3/8)ⁿ/δ² (Eq. 26). The embedding "must be chosen particularly carefully such that the fidelity between any pair of encoded quantum states is at least in Ω(1/poly(n))". — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Theorem 3 (noise):** for an L-layer embedding under layerwise Pauli noise with parameter q < 1:
  - Fidelity kernel: |κ̃ − 1/2ⁿ| ≤ q^{2L+1} ‖ρ₀ − 𝟙/2ⁿ‖₂² (Eq. 32).
  - Projected kernel: |κ̃ − 1| ≤ (8 ln 2) γ n q^{b(L+1)} S₂(ρ₀‖𝟙/2ⁿ), with b ≈ 0.72 (Eq. 33).
  Concentration is exponential in depth L. — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Proposition 4:** kernel-target alignment for training parametrized embeddings is also subject to concentration, with variance bound Eq. (37). Avoid barren-plateau-inducing features (global measurements, deep unstructured circuits) in trainable embeddings. — [arXiv PDF](https://arxiv.org/abs/2208.11060)
- **Discussion / mitigation:**
  - Problem-agnostic embeddings are "typically highly expressive and as such should generally be avoided".
  - Fidelity kernels "should only be used for datasets where the data-embedded states are 'not too distant'".
  - Appendix: rescaling inputs with a hyperparameter (Shaydulin & Wild; Canatar et al.) avoids expressivity-induced concentration, but Slattery et al. showed numerically (up to 20 qubits) that "this approach is unlikely to provide any quantum advantage over classical models".
  — [arXiv PDF](https://arxiv.org/abs/2208.11060)

### Inferences
- For our qubit counts (likely ≤ 10–20, one qubit per selected EEG feature), concentration is not guaranteed but must be checked empirically. Report the off-diagonal kernel-value distribution (mean, variance) per feature map and bandwidth, and compare its variance with the shot-noise variance (see A10).
- An unscaled IQP/ZZ map with angles of order π² on standardized EEG features is exactly the highly expressive regime where concentration hits (see A3/A5). A bandwidth/scaling hyperparameter is mandatory.

### Gaps
- Exact equation numbers in the Nature Communications version were not checked (paywall redirect); the numbers above are from arXiv v2.

---

## A3. Shaydulin & Wild (2022), "Importance of kernel bandwidth in quantum machine learning", and Canatar et al. (2023), "Bandwidth enables generalization in quantum kernel models"

### Takeaway
Multiplying the inputs by a scaling factor (λ in Shaydulin & Wild, c in Canatar et al.) acts as a quantum-kernel bandwidth. The default scale (1) is "a bad choice" and gives near-chance accuracy on 20+ qubits. Tuning it by CV restores accuracy competitive with the classical RBF SVM. Canatar et al. show theoretically that bandwidth controls the spectrum of the kernel integral operator (the inductive bias); it enables generalization only when the target is aligned with the kernel.

### Cited Findings
- **Citations:** R. Shaydulin, S. M. Wild, Phys. Rev. A 106, 042407 (2022), DOI 10.1103/PhysRevA.106.042407, arXiv:2111.05451. — [arXiv](https://arxiv.org/abs/2111.05451). A. Canatar, E. Peters, C. Pehlevan, S. M. Wild, R. Shaydulin, arXiv:2206.06686 (v3, 18 Jun 2023), published in Transactions on Machine Learning Research (2023) per search results; the TMLR listing was not opened, so the venue is UNVERIFIED at the primary-page level. — [arXiv](https://arxiv.org/abs/2206.06686)
- **Shaydulin & Wild, fidelity kernel and IQP feature map:**
  - Kernel: K_ij = |⟨x_i|x_j⟩|², with |x_i⟩ = U_enc(x_i)|0⟩.
  - Eq. (4): |x_i⟩ = U_Z(x_i) H^{⊗d} U_Z(x_i) H^{⊗d} |0^d⟩.
  - Eq. (5): U_Z(x_i) = exp( Σ_{j=1}^{d} λ x_ij Z_j + Σ_{j=1}^{d} Σ_{j'=1}^{d} λ² x_ij x_ij' Z_j Z_j' ). The imaginary unit is not printed in the extracted text and is presumably implied.
  - λ > 0 is equivalent to the rescaling x_i ← λx_i and "can be subsumed into the definition of the input data".
  — [arXiv PDF](https://arxiv.org/abs/2111.05451)
- **Shaydulin & Wild, Hamiltonian-evolution map (Eqs. 2–3):** |x_i⟩ = (∏_{j=1}^{d} exp(−i (t/T) x_ij H_j^{XYZ}))^T ⊗_{j=1}^{n+1}|ψ_j⟩, with H_j^{XYZ} = X_jX_{j+1} + Y_jY_{j+1} + Z_jZ_{j+1} and Haar-random single-qubit |ψ_j⟩. The evolution time t plays the bandwidth role. — [arXiv PDF](https://arxiv.org/abs/2111.05451)
- **Shaydulin & Wild, setup:** Fashion-MNIST, Kuzushiji-MNIST and PLAsTiCC. Inputs standardized, then PCA; 800 train / 200 test; up to 26 qubits. — [arXiv HTML](https://arxiv.org/html/2111.05451v4)
- **Shaydulin & Wild, results:** "Counterintuitively, the scaling factor of one … is a bad choice for all the datasets and feature maps considered". With t = d/3 (the Huang et al. setting), accuracy fell toward 0.5 at about 20 qubits. With t = 0.05, performance increased with qubit count until it plateaued at about 14 qubits on Fashion-MNIST, approaching the best classical methods. — [arXiv HTML](https://arxiv.org/html/2111.05451v4)
- **Shaydulin & Wild, tuning:** the SVM penalty C was chosen by 5-fold CV over a grid from 0.006 to 1024. The scaling factor was chosen by inspection; "finding the correct order of magnitude is often sufficient". — [arXiv HTML](https://arxiv.org/html/2111.05451v4)
- **Canatar et al., toy model (Eq. 6):** U(x^(j)) = R_x(c x^(j)), k(x, x') = ∏_{j=1}^{n} cos²(c (x^(j) − x'^(j))/2), with c ∈ [0, 1]. "the factor c restricts features ρ(x) to a smaller region of the Bloch sphere", so the kernel matrix is no longer diagonal. — [arXiv PDF](https://arxiv.org/abs/2206.06686)
- **Canatar et al., IQP map with bandwidth (Appendix E):** U_IQP(x) = U_Z(x) H^{⊗n} U_Z(x) H^{⊗n}, U_Z(x) = exp( c Σ_j x_j Z_j + c² Σ_{j,j'} x_j x_j' Z_j Z_j' ), and K_IQP(x^μ, x^ν) = Tr[ρ_IQP(x^μ) ρ_IQP(x^ν)]. — [arXiv PDF](https://arxiv.org/abs/2206.06686)
- **Canatar et al., Table 2 (n = 22 dims, SVM test accuracy), c* tuned by CV vs c = 1:**

  | Dataset | IQP c* | IQP c = 1 | EVO c* | EVO c = 1 |
  |---|---|---|---|---|
  | FMNIST | 0.926 | 0.542 | 0.916 | 0.643 |
  | KMNIST | 0.915 | 0.629 | 0.914 | 0.600 |
  | PLAsTiCC | 0.789 | 0.5 | 0.788 | 0.613 |

  Random guess is 0.5. — [arXiv PDF](https://arxiv.org/abs/2206.06686)
- **Canatar et al., spectrum and alignment:** bandwidth "controls the spectrum of the kernel integral operator and thereby the inductive bias". Spectra are flat without bandwidth tuning. But "the task alignment with the quantum kernels depends significantly on the choice of the dataset, and it remains poor even with the bandwidth cure… bandwidth does not guarantee generalization". — [arXiv PDF](https://arxiv.org/abs/2206.06686)
- **Counterpoint, Slattery et al. (2023):** "general-purpose hyperparameter tuning techniques proposed to improve the generalization of quantum kernels lead to the kernel becoming well-approximated by a classical kernel, removing the possibility of quantum advantage". Phys. Rev. A 107, 062417 (2023), arXiv:2211.16551 (abstract only read). — [arXiv](https://arxiv.org/abs/2211.16551)

### Inferences
- Bandwidth (λ or c, or the PQK γ and t) must be a tuned hyperparameter in inner CV, with a log-spaced grid spanning at least two orders of magnitude (e.g., 0.01–1). Fixing it at 1 makes the quantum kernel artificially weak and the comparison unfair to the quantum model.
- Conversely, when the tuned quantum kernel matches the RBF SVM, Slattery et al. predict it may simply be approximating a classical kernel. Computing the geometric difference (A4) or the kernel alignment with the RBF Gram matrix is a cheap diagnostic.

### Gaps
- The TMLR listing for Canatar et al. was not opened directly.

---

## A4. Huang et al. (2021), "Power of data in quantum machine learning": projected quantum kernels and geometric difference

### Takeaway
With data, classical learners can match quantum models even on functions that are hard to compute classically. The geometric difference g(K^C‖K^Q) is a label-independent pre-screen: if g is small relative to √N, a classical kernel model is guaranteed similar or better complexity, so advantage is impossible on that dataset. Projected quantum kernels (based on 1-RDMs) increase g relative to fidelity kernels, whose Gram matrices approach the identity in high effective dimension.

### Cited Findings
- **Citation:** H.-Y. Huang, M. Broughton, M. Mohseni, R. Babbush, S. Boixo, H. Neven, J. R. McClean, Nature Communications 12, 2631 (2021), DOI 10.1038/s41467-021-22539-9, arXiv:2011.01938. — [arXiv](https://arxiv.org/abs/2011.01938)
- **Prediction error bound and model complexity:** the bound is c√(s_K(N)/N). The model complexity is s_K(N) = Σ_{i,j} (K⁻¹)_ij Tr(O^U ρ(x_i)) Tr(O^U ρ(x_j)) (Eq. 4) and equals ‖w‖² of the trained model. Kernels are normalized so that Tr(K) = N. — [arXiv PDF](https://arxiv.org/abs/2011.01938)
- **Geometric difference (Eq. 5):** g₁₂ = g(K¹‖K²) = √( ‖ √K² (K¹)⁻¹ √K² ‖_∞ ), where ‖·‖_∞ is the spectral norm and Tr(K¹) = Tr(K²) = N. Then s_{K¹} ≤ g₁₂² s_{K²}. For classical vs quantum, s_C ≤ g_CQ² s_Q (Eq. 6), so if g_CQ is small, "the classical ML model will always have a similar or better model complexity". g is computed by SVD in O(N³). — [arXiv PDF](https://arxiv.org/abs/2011.01938)
- **Regularized version (Appendix F, Eq. F19):** g_gen = √( ‖ √K¹ √K² (K² + λI)⁻² √K² √K¹ ‖_∞ ), which reduces to √‖√K¹ (K²)⁻¹ √K¹‖_∞ at λ = 0. The training-error companion is g_tra = λ √‖√K¹ (K² + λI)⁻² √K¹‖_∞ (Eq. F20). "In the numerical experiment, we report g_gen … with the largest λ such that the training error g_tra ≤ 0.045". Note: in the appendix the roles of K¹ and K² are swapped relative to main-text Eq. 5. For g_CQ in the main-text sense, the kernel being approximated (K^Q) is the outer one and the approximating kernel (K^C) is regularized. — [arXiv PDF](https://arxiv.org/abs/2011.01938)
- **Flowchart (Fig. 1b):**
  - If g_CQ ≪ √N: "Classical ML predicts similar or better than the quantum ML".
  - If g_CQ ∝ √N: a dataset with potential quantum advantage "can be constructed".
  - Then a dimension test (min(d, Tr(O²)) ≪ N) and a label-specific complexity test (s_C vs s_Q relative to N).
  In practice, "one should consider the geometric difference with respect to a suite of optimized classical ML models". — [arXiv PDF](https://arxiv.org/abs/2011.01938)
- **Projected quantum kernel (Eq. 9):** k^PQ(x_i, x_j) = exp(−γ Σ_k ‖ρ_k(x_i) − ρ_k(x_j)‖_F²), with ρ_k(x_i) = Tr_{j≠k}[ρ(x_i)] (1-RDM). When the effective dimension is large, the fidelity kernel "will regard all data to be far from each other and the kernel matrix K^Q will be close to identity", giving a small g_CQ. "the classical projection increases rather than decreases the geometric difference". — [arXiv PDF](https://arxiv.org/abs/2011.01938)
- **Embeddings (Appendix L):**
  - E1, separable: |x_i⟩ = ⊗_j e^{−iX_j x_ij}|0ⁿ⟩ (L1).
  - E2, IQP: U_Z(x_i) H^{⊗n} U_Z(x_i) H^{⊗n}|0ⁿ⟩ with U_Z(x_i) = exp(Σ_j x_ij Z_j + Σ_j Σ_j' x_ij x_ij' Z_j Z_j') (L2–L3). The authors note that the original Havlíček map used (π − x_ij)(π − x_ij') with x ∈ [0, 2π]ⁿ, changed here because the data are centred at 0 with SD 1.
  - E3, 1D-Heisenberg Trotterized evolution with T = 20 and t = n/3 (L4).
  — [arXiv PDF](https://arxiv.org/abs/2011.01938)
- **Numerics:** Fashion-MNIST, PCA to n dims, standardized, 800 points subsampled, up to 30 qubits. "small geometric difference g always results in classical ML being competitive or outperforming"; the projected kernel beat the best classical ML on the engineered dataset (Q, E3) (Fig. 3). — [arXiv PDF](https://arxiv.org/abs/2011.01938)

### Inferences
- With N ≈ 40–52 training subjects per fold, √N ≈ 6–7. Computing g(K^RBF‖K^Q) (trace-normalized, regularized as in F19) per feature map gives a label-free statement of whether any quantum advantage is even possible. A small g supports a finding of "no advantage" as expected rather than a failure of tuning.

### Gaps
- None material for design purposes.

---

## A5. Havlíček et al. (2019), "Supervised learning with quantum-enhanced feature spaces": the ZZ feature map

### Takeaway
The original "ZZ"/IQP feature map is 𝒰_Φ(x) = U_Φ(x) H^{⊗n} U_Φ(x) H^{⊗n}, with diagonal U_Φ(x) = exp(i Σ_S φ_S(x) ∏_{i∈S} Z_i), φ_i = x_i, φ_{i,j} = (π − x_i)(π − x_j), and data in (0, 2π]. The kernel |⟨Φ(x)|Φ(z)⟩|² is estimated from the frequency of the all-zero string over R shots, needing O(ε⁻²) shots per entry.

### Cited Findings
- **Citation:** V. Havlíček, A. D. Córcoles, K. Temme, A. W. Harrow, A. Kandala, J. M. Chow, J. M. Gambetta, Nature 567, 209–212 (2019), DOI 10.1038/s41586-019-0980-2, arXiv:1804.11326. — [arXiv](https://arxiv.org/abs/1804.11326)
- **Feature map (main text, and Supplement Eq. 26):** 𝒰_Φ(x) = U_Φ(x) H^{⊗n} U_Φ(x) H^{⊗n}, with U_Φ(x) = exp( i Σ_{S⊆[n]} φ_S(x) ∏_{i∈S} Z_i ). Restricted to |S| ≤ 2 (Ising-type) on the chip connectivity graph. Gates: U_{φ{k,l}}(x) = exp(i φ_{k,l}(x) Z_k Z_l) and U_{φ{k}}(x) = exp(i φ_k(x) Z_k) (Eq. 27). — [arXiv PDF](https://arxiv.org/abs/1804.11326)
- **Experiment:** "We use the map for n = d = 2 qubits … with φ_{i}(x) = x_i and φ_{1,2}(x) = (π − x₁)(π − x₂)". Data x ∈ (0, 2π]²; labels generated by the model itself with gap Δ = 0.3 (artificial data "that can be fully separated by our feature map"); 20 training and 20 test points per label. — [arXiv PDF](https://arxiv.org/abs/1804.11326)
- **Kernel and hardness:** K(x, z) = |⟨Φ(x)|Φ(z)⟩|². Evaluating the inner product for a single diagonal layer is #P-hard exactly, but additive-error simulation of one layer is classically efficient. The authors "conjecture that the evaluation of inner products generated from circuits with two basis changes and diagonal gates up to additive error to be hard". Product-state feature maps "can immediately be implemented classically". — [arXiv PDF](https://arxiv.org/abs/1804.11326)
- **Estimation:** apply 𝒰_Φ†(x)𝒰_Φ(z) to |0ⁿ⟩, "measure the final state in the Z-basis R times and record the number of all zero strings 0ⁿ. The frequency of this string is the estimate of the transition probability". The error is ε̃ with O(ε̃⁻²) shots. For the whole Gram matrix, ‖K − K̂‖ ≤ ε needs R = O(ε⁻²|T|⁴) total shots. "The sampling error can compromise the positive semi-definiteness of the kernel". The hardware run used 50,000 shots per entry with error mitigation. Accuracy was 100% on Sets I and II and 94.75% average on Set III. — [arXiv PDF](https://arxiv.org/abs/1804.11326)
- **Library conventions (UNVERIFIED, docs not accessed this session):** Qiskit's ZZFeatureMap is commonly stated to use the (π − x_i)(π − x_j) pair map by default, while PennyLane's IQPEmbedding (used by Bowles et al.) uses x_i·x_j products.

### Inferences
- With (π − x_i)(π − x_j) and x ∈ (0, 2π], the pair angles reach π² ≈ 9.9 rad. Standardized EEG features (mean 0, SD 1) map to (π − x)² ≈ 10 rad as well, a large-angle regime prone to concentration (A2) and to the bad-bandwidth regime (A3). State the exact feature-map formula and scaling used, and tune a bandwidth.
- The original data were constructed to be separable by the quantum map itself. Real EEG data carry no such guarantee, so the Havlíček demo is not evidence of advantage on real data.

### Gaps
- Default library behaviour (Qiskit/PennyLane) needs checking in their docs.

---

## A6. Schuld, Sweke & Meyer (2021) and Pérez-Salinas et al. (2020): data re-uploading and the Fourier-series view

### Takeaway
A PQC model f_θ(x) = ⟨0|U†(x, θ) M U(x, θ)|0⟩ is a partial Fourier series whose frequency spectrum is fixed by the eigenvalues of the encoding generators. The coefficients come from the trainable blocks and the observable. With Pauli-rotation encoding repeated r times (serially, i.e. re-uploading, or in parallel), the spectrum is the integers {−r, …, r}. Input scaling must therefore match the target's frequencies. Pérez-Salinas et al. showed that re-uploading makes even a single qubit a universal classifier.

### Cited Findings
- **Citations:** M. Schuld, R. Sweke, J. J. Meyer, Phys. Rev. A 103, 032430 (2021), DOI 10.1103/PhysRevA.103.032430, arXiv:2008.08605. — [arXiv](https://arxiv.org/abs/2008.08605). A. Pérez-Salinas, A. Cervera-Lierta, E. Gil-Fuster, J. I. Latorre, Quantum 4, 226 (2020), DOI 10.22331/q-2020-02-06-226, arXiv:1907.02085. — [arXiv](https://arxiv.org/abs/1907.02085)
- **SSM model and spectrum:**
  - Model: f_θ(x) = ⟨0|U†(x, θ) M U(x, θ)|0⟩ (Eq. 3), with U = W^(L+1) S(x) W^(L) … W^(2) S(x) W^(1) and encoding S(x) = e^{−ixH}.
  - Series: f(x) = Σ_{ω∈Ω} c_ω e^{iωx} (Eq. 11), with spectrum Ω = {Λ_k − Λ_j, k, j ∈ [d]^L} (Eq. 10), where Λ are sums of L eigenvalues of H.
  - c_ω = Σ_{Λ_k − Λ_j = ω} a_kj (Eq. 12); 0 ∈ Ω, Ω = −Ω, c_ω = c*_{−ω}, so f is real.
  - Spectrum size K = (|Ω| − 1)/2 and degree D = max Ω.
  — [arXiv PDF](https://arxiv.org/abs/2008.08605)
- **Pauli encodings (§II.B):** for H = σ/2, a single encoding gives only f(x) = A sin(x + B) + C. With r parallel (Eqs. 17–25) or r serial repetitions (Eq. 26), Ω_par = Ω_seq = {−r, …, r}: "a quantum model with r sequential repetitions of the single-qubit Pauli encoding can be expressed as a truncated Fourier series of degree r". Upper bound: K ≤ d^{2L}/2 − 1 (Eq. 27). — [arXiv PDF](https://arxiv.org/abs/2008.08605)
- **Scaling matters (Fig. 3):** a Pauli-X-encoded model "can only learn to fit a Fourier series of a single frequency – and only if that frequency is exactly matched by how the data is scaled". Rescaling x → 2x makes the target unlearnable. "the expressivity of the corresponding quantum model is fundamentally limited by the data encoding strategy". — [arXiv PDF](https://arxiv.org/abs/2008.08605)
- **Universality:** some quantum models can realise any set of Fourier coefficients. If the accessible spectrum is asymptotically rich enough, these models are universal function approximators (abstract). — [arXiv](https://arxiv.org/abs/2008.08605)
- **Pérez-Salinas et al.:** "A single qubit provides sufficient computational capabilities to construct a universal quantum classifier when assisted with a classical subroutine… The key ingredient … is to allow for multiple data re-uploading". Layers are L(i) = U(θ_i + w_i ∘ x) (Eq. 5), with trainable weights w_i and offsets θ_i; the circuit is U(φ, x) = L(N) … L(1) (Eq. 4). Cost functions are a fidelity cost and a weighted fidelity cost (§2.3). Extending to several qubits "enhances the efficiency of the strategy as entanglement expands the superpositions". — [arXiv PDF](https://arxiv.org/abs/1907.02085)

### Inferences
- In our re-uploading VQC, the trainable per-feature input weights w (Pérez-Salinas; ω in Bowles) are the frequency-matching mechanism. Bowles et al. found them to be the most important ingredient (A1). Keep them, and report the number of layers L, because L sets the maximum frequency per feature.
- The Fourier view gives the natural classical counterparts: a trigonometric-polynomial or random-Fourier-feature model with the same spectrum (A7).

### Gaps
- None for design purposes.

---

## A7. Classical surrogates and dequantization: Landman et al. (2023), Schreiber et al. (2023), Sweke et al. (2025)

### Takeaway
Because re-uploading PQCs are trigonometric polynomials with a known spectrum, classical models can sample or fit that spectrum: random Fourier features (Landman; Sweke) or an explicitly fitted classical surrogate (Schreiber). These are the fairest "matched" classical baselines for a VQC. Dequantization by RFF is possible for some architectures but not generically.

### Cited Findings
- **Landman et al.:** J. Landman, S. Thabet, C. Dalyac, H. Mhiri, E. Kashefi, arXiv:2210.13200; ICLR 2023 poster. They "propose a classical sampling method that may closely approximate a VQC with Hamiltonian encoding, given only the description of its architecture… we show that the number of required samples grows favorably with the size of the quantum spectrum. This tool therefore questions the hope for quantum advantage from VQCs in many cases". With simple Pauli encodings, "the large quantum feature space is not fully exploited, making RFF even more efficient". — [arXiv PDF](https://arxiv.org/abs/2210.13200); venue: [ICLR 2023 poster page](https://iclr.cc/virtual/2023/poster/11652)
- **Schreiber et al.:** F. J. Schreiber, J. Eisert, J. J. Meyer, Phys. Rev. Lett. 131, 100803 (2023), DOI 10.1103/PhysRevLett.131.100803, arXiv:2206.11740. A classical surrogate is "a classical model which can be efficiently obtained from a trained quantum learning model and reproduces its input-output relations". "As it is possible to directly optimize the ansatz of the classical surrogate, they create a natural benchmark the quantum model has to outperform. We show that large classes of well-analyzed re-uploading models have a classical surrogate… these quantum models show no advantage in performance or trainability in the problems we analyze. This leaves only generalization capability as possible point of quantum advantage". — [arXiv PDF](https://arxiv.org/abs/2206.11740)
- **Sweke et al.:** R. Sweke, E. Recio-Armengol, S. Jerbi, E. Gil-Fuster, B. Fuller, J. Eisert, J. J. Meyer, Quantum 9, 1640 (2025), DOI 10.22331/q-2025-02-20-1640, arXiv:2309.11647. They establish "necessary and sufficient conditions under which RFF does indeed provide an efficient dequantization of variational quantum machine learning for regression".
  - "RFF-based linear regression cannot be a generic dequantization technique".
  - "There exist practically relevant PQCs, and regression problems, for which RFF-based linear regression can be guaranteed to efficiently produce output models which perform as well as the best possible output of PQC based optimization".
  - Sufficient for polynomial M and n: ‖T_{K_D}‖ = Ω(1/poly(d)) and an RKHS-norm bound C = O(poly(d)).
  — [arXiv PDF](https://arxiv.org/abs/2309.11647)

### Inferences
- For the VQC arm, add (i) an RFF/trigonometric-feature linear model sampling the same integer frequency set {−L, …, L}^d (or its truncation) and (ii) an RBF-SVM/MLP. That separates "the model class is weak" from "the quantum implementation is weak".
- Both Schreiber and Sweke study regression or synthetic tasks, so any transfer to small-n EEG classification is an inference.

### Gaps
- Exact RFF sampling bounds from Landman et al. were not transcribed (not needed for design).

---

## A8. Barren plateaus: McClean (2018), Cerezo (2021), Larocca (2025)

### Takeaway
Random or deep PQCs and global cost functions give exponentially vanishing gradients (barren plateaus). Local costs and shallow, log-depth circuits avoid them. The review stresses that barren-plateau-free architectures are often classically simulable. At our small qubit counts barren plateaus are a minor issue, but the design choices (local observable, shallow depth) should still be stated.

### Cited Findings
- **McClean et al.:** J. R. McClean, S. Boixo, V. N. Smelyanskiy, R. Babbush, H. Neven, Nature Communications 9, 4812 (2018), DOI 10.1038/s41467-018-07090-4, arXiv:1803.11173. "for a wide class of reasonable parameterized quantum circuits, the probability that the gradient along any reasonable direction is non-zero to some fixed precision is exponentially small as a function of the number of qubits… related to the 2-design characteristic of random circuits". — [arXiv PDF](https://arxiv.org/abs/1803.11173)
- **Cerezo et al.:** M. Cerezo, A. Sone, T. Volkoff, L. Cincio, P. J. Coles, Nature Communications 12, 1791 (2021), DOI 10.1038/s41467-021-21728-w, arXiv:2001.00550. "defining C in terms of global observables leads to exponentially vanishing gradients (i.e., barren plateaus) even when V(θ) is shallow… defining C with local observables leads to at worst a polynomially vanishing gradient, so long as the depth of V(θ) is O(log n)". — [arXiv PDF](https://arxiv.org/abs/2001.00550)
- **Larocca et al. (review):** M. Larocca, S. Thanasilp, S. Wang, K. Sharma, J. Biamonte, P. J. Coles, L. Cincio, J. R. McClean, Z. Holmes, M. Cerezo, Nature Reviews Physics 7, 174–189 (2025), DOI 10.1038/s42254-025-00813-9, arXiv:2405.00781. A barren plateau is defined by Var_θ[ℓ_θ(ρ, O)] or Var_θ[∂_μ ℓ_θ(ρ, O)] ∈ O(1/bⁿ) (Eq. 6). Barren plateaus "ultimately arise from a curse of dimensionality". The review has a section on barren plateaus and classical simulability ("Classical simulability of BP-free models"). — [arXiv PDF](https://arxiv.org/abs/2405.00781)

### Inferences
- Use a local readout (single-qubit ⟨Z⟩) and shallow depth for the VQC, and report gradient variance at initialization if training stalls.
- The barren-plateau and concentration literatures share one lesson: what avoids these pathologies tends to be classically tractable. That reinforces including separable and RFF controls.

### Gaps
- None.

---

## A9. Schuld & Killoran (2022), "Is quantum advantage the right goal for quantum machine learning?"

### Takeaway
A perspective arguing that "beating classical ML" is a poorly posed target at current scales. It supports framing our study as a careful, well-controlled comparison and characterization rather than an advantage claim.

### Cited Findings
- **Citation:** M. Schuld, N. Killoran, PRX Quantum 3, 030101 (2022), DOI 10.1103/PRXQuantum.3.030101, arXiv:2203.01340. — [arXiv](https://arxiv.org/abs/2203.01340)
- "In this perspective we explain why it is so difficult to say something about the practical power of quantum computers for machine learning with the tools we are currently using. We argue that these challenges call for a critical debate on whether quantum advantage and the narrative of 'beating' classical machine learning should continue to dominate the literature" (abstract). — [arXiv PDF](https://arxiv.org/abs/2203.01340)
- "showing that quantum can beat classical machine learning may only be possible in highly abstract settings or on very small scales at this stage. Focusing on quantum advantage therefore means focusing only on a biased subset of models, datasets and theoretical approaches" (Introduction). — [arXiv PDF](https://arxiv.org/abs/2203.01340)

### Inferences
- Pre-register the hypotheses as non-inferiority/equivalence questions (e.g., "is quantum kernel X practically equivalent to RBF-SVM within a ROPE?") rather than superiority only. This matches the Bayesian ROPE framework in B3.

### Gaps
- None.

---

## A10. Shot-noise estimation of fidelity kernels (compute-uncompute vs SWAP test)

### Takeaway
A compute-uncompute (Loschmidt echo) kernel estimate is a binomial proportion: unbiased, with variance k(1−k)/R. A SWAP-test estimate is 2p̂ − 1, with variance (1−k²)/R, which is far noisier for small k. Finite shots can break positive semi-definiteness, and concentrated kernels become uninformative unless the shot count is exponential in n. Training cost grows polynomially but steeply in N.

### Cited Findings
- **Compute-uncompute:** frequency of 0ⁿ over R shots estimates |⟨Φ(x)|Φ(z)⟩|². Additive error ε̃ needs O(ε̃⁻²) shots per entry; an operator-norm-ε Gram matrix needs R = O(ε⁻²|T|⁴) total; sampling error can break positive semi-definiteness. — [Havlíček et al., arXiv:1804.11326](https://arxiv.org/abs/1804.11326)
- **SWAP test:** outcome +1 with probability p₊ = 1/2 + κ^FQ/2. Loschmidt echo: score +1 for the all-zero bitstring and 0 otherwise. Estimator κ̂ = (1/N) Σ_m λ_m (Eq. 12). — [Thanasilp et al., arXiv:2208.11060](https://arxiv.org/abs/2208.11060)
- **Training complexity:** "the dual problem can be solved in O(M^{4.67}/ε²) quantum circuit evaluations, where M denotes the size of the data set". For the kernelized primal via a Pegasos generalization: O(min{M²/ε⁶, 1/ε¹⁰}) evaluations (under an empirically motivated assumption). — [Gentinetta et al., Quantum 8, 1225 (2024), arXiv:2203.00031](https://arxiv.org/abs/2203.00031)
- **Noise and finite sampling (abstract only):** the paper analyzes "under which conditions noise from device imperfections influences the predicted kernel and provide[s] a strategy to mitigate these detrimental effects", and addresses "the influence of finite sampling and derive[s] bounds that put guarantees on the quality of the kernel matrix". The specific mitigation (e.g., PSD projection by eigenvalue clipping) is UNVERIFIED. — [Hubregtsen et al., Phys. Rev. A 106, 042431 (2022), arXiv:2105.02276](https://arxiv.org/abs/2105.02276)

### Inferences (derivations from the cited outcome models; my own)
- **Compute-uncompute:** m ~ Binomial(R, k), k̂ = m/R, E[k̂] = k, Var[k̂] = k(1 − k)/R. Diagonal entries are exactly 1 and need no measurement.
- **SWAP test:** m ~ Binomial(R, (1 + k)/2), k̂ = 2m/R − 1, E[k̂] = k, Var[k̂] = (1 − k)(1 + k)/R = (1 − k²)/R. The estimate can be negative, and the test needs 2n + 1 qubits.
- At k = 0.05 and R = 1000: SD ≈ 0.0069 (compute-uncompute) vs ≈ 0.0316 (SWAP), so the SWAP test is about 4.6× noisier.
- **Concentration diagnostic:** if the off-diagonal spread of exact kernel values, SD_x(k), is not much larger than √(k̄(1−k̄)/R), the shot-noise Gram matrix is dominated by noise (the finite-n version of Thanasilp's Proposition 1).
- **Circuit counts for our design:** with N = 60 subjects and 5-fold CV, each fold needs 48·47/2 = 1,128 training pairs plus 12·48 = 576 test pairs. If the feature transform is label-free and fit on all data, the full Gram matrix (60·59/2 = 1,770 unique pairs) can be computed once per hyperparameter setting and sliced for every fold and repetition. But if scaling or feature selection is fit inside each training fold (required to avoid leakage), kernel entries change per fold. Then the cost is about 1,704 circuits × 50 outer folds × inner-CV fits × grid size, unless the per-feature scaling is fixed a priori (e.g., a fixed physical range) rather than learned.
- **Simulation:** for a statevector simulation with exact kernels, add a shot-noise sensitivity analysis (e.g., R ∈ {100, 1,000, 10,000}, binomial resampling of exact k). The claim "robust to finite shots" then becomes testable.

### Gaps
- Hubregtsen et al.'s bounds and mitigation were not read beyond the abstract.

---

## B1. Nadeau & Bengio (2003): the corrected resampled t-test

### Takeaway
Train/test resampling estimates are positively correlated, so the naive variance σ̂²/J underestimates the true variance. Nadeau & Bengio replace 1/J with 1/J + n₂/n₁, where n₂ is the test size and n₁ the training size. This follows from approximating the correlation between resamples by ρ₀ = n₂/(n₁ + n₂).

### Cited Findings
- **Citations:** C. Nadeau, Y. Bengio, "Inference for the generalization error", Machine Learning 52, 239–281 (2003), DOI 10.1023/A:1024068626366. The journal text was not accessible (Springer paywall), so section and equation numbers in the journal version are UNVERIFIED. The NIPS 1999 conference version, of the same title, was read. — [NIPS 1999 paper](https://papers.nips.cc/paper/1661-inference-for-the-generalization-error)
- **Derivation (NIPS 1999 §4, "1st Method: Corrected Resampled t-Test"):** with J resampled estimates μ̂_j having variance σ² and pairwise correlation ρ, E[σ̂²] = σ²(1 − ρ) and Var[μ̂] = σ²(ρ + (1−ρ)/J). Hence (1/J + ρ/(1−ρ)) σ̂² is unbiased for Var[μ̂]. ρ is unknown and hard to estimate, so the "naive surrogate" ρ₀ = n₂/(n₁ + n₂) is used, giving the estimator (1/J + n₂/n₁) σ̂². "This will tend to overestimate or underestimate Var[…] according to whether ρ₀ > ρ or ρ₀ < ρ". (The OCR of the PDF is partly garbled; the structure matches the restatements below.) — [NIPS 1999 paper](https://papers.nips.cc/paper/1661-inference-for-the-generalization-error)
- **Restatement:** t = ((1/n) Σ_j x_j) / √((1/n + n₂/n₁) σ̂²), with n − 1 degrees of freedom, where x_j = a_j − b_j are paired accuracy differences over n runs. Nadeau and Bengio "suggest that '... normal usage would call for n₁ to be 5 or 10 times larger than n₂ ...'". Empirically "the Type I error is close to the significance level, and, unlike McNemar's test and the 5×2cv test, it does not suffer from high Type II error". — [Bouckaert & Frank 2004, §3.2](https://researchcommons.waikato.ac.nz/handle/10289/1451)
- **No unbiased variance estimator exists:** "there exists no universal (valid under all distributions) unbiased estimator of the variance of K-fold cross-validation… naive estimators (that don't take into account the error correlations due to the overlap between training and test sets) grossly underestimate variance". — [Bengio & Grandvalet, JMLR 5:1089–1105 (2004)](https://jmlr.org/papers/v5/grandvalet04a.html)
- Benavoli et al. note that Nadeau & Bengio studied random train/test resampling, "However the correlation heuristic by Nadeau and Bengio (2003) has since become commonly used to analyse the cross-validation results (Bouckaert, 2003)" (footnote 2). — [Benavoli et al. 2017](https://jmlr.org/papers/v18/16-305.html)

### Inferences
- The correction is a heuristic. It is calibrated on average in their simulations, not exact. Report it as "approximately calibrated", and consider permutation tests as a check (B6).

### Gaps
- Journal-version section and equation numbers are unverified.

---

## B2. Bouckaert & Frank (2004): the corrected repeated k-fold CV test

### Takeaway
For r × k-fold CV, use t = m / √((1/(k·r) + n₂/n₁) σ̂²) over all k·r paired fold differences. 10 × 10-fold CV with this correction gave the best replicability. The degrees of freedom in this setup are k·r − 1. A "calibrated df" alternative (Bouckaert 2003) exists, but I could not verify it.

### Cited Findings
- **Citation:** R. R. Bouckaert, E. Frank, "Evaluating the replicability of significance tests for comparing learning algorithms", in Advances in Knowledge Discovery and Data Mining (PAKDD 2004), LNCS 3056, pp. 3–12, Springer, DOI 10.1007/978-3-540-24775-3_3. The accepted manuscript was read. — [Waikato Research Commons](https://researchcommons.waikato.ac.nz/handle/10289/1451)
- **§3.3 formula:**
  - Fold differences: x_ij = a_ij − b_ij for fold i and run j.
  - Mean: m = (1/(k·r)) Σ_i Σ_j x_ij; variance: σ̂² = (1/(k·r − 1)) Σ_i Σ_j (x_ij − m)².
  - Under (false) independence, t = m/√((1/(k·r)) σ̂²) with df = k·r − 1. "the independence assumption is highly flawed, and tests based on this assumption show very high Type I error".
  - Corrected: t = m / √( (1/(k·r) + n₂/n₁) σ̂² ), "where n₁ is the number of instances used for training, and n₂ the number of instances used for testing. We call this test the 'corrected repeated k-fold cv test'".
  The paper defines df = k·r − 1 for the k·r statistic and does not state a different df for the corrected version. — [Bouckaert & Frank 2004](https://researchcommons.waikato.ac.nz/handle/10289/1451)
- **Conclusion (§5):** "good replicability was obtained using 100 runs of random subsampling in conjunction with Nadeau and Bengio's corrected resampled t-test, and replicability improved even further by using 10-times 10-fold cross-validation instead of random subsampling. Both methods are acceptable but for best replicability we recommend the latter one". Table 5 consistency (%) for "corrected 10x10 fold cv": 91.9, 80.3, 76.7, 98.9, 76.7; plain 10-fold CV: 49.7, 47.6, 33.2, 90.8, 33.2. — [Bouckaert & Frank 2004](https://researchcommons.waikato.ac.nz/handle/10289/1451)
- **5×2cv problems:** the 5×2cv statistic t = x₁₁ / √((1/5) Σ_j σ̂_j²), with 5 df, uses only x₁₁ in the numerator, so "the outcome of the test is strongly dependent on the particular partitioning". Hence low replicability. — [Bouckaert & Frank 2004, §3.1](https://researchcommons.waikato.ac.nz/handle/10289/1451)
- **Related:** Bouckaert (ICML 2004) found that plain resampling and 10-fold CV have unacceptable replicability (below 50%), and that a "sorted runs" scheme with a t-test needs no variance correction "or degrees of freedom [2]". [2] is Bouckaert's 2003 calibrated-tests paper. — [Bouckaert, ICML 2004](https://icml.cc/Conferences/2004/proceedings/papers/61.pdf)
- **UNVERIFIED:** Bouckaert (2003, ICML), "Choosing between two learning algorithms based on calibrated tests", is often cited as recommending calibrated df (e.g., df = 10 for 10 × 10 CV). Not read.

### Inferences (applied to our design)
- k = 5, r = 10: n = 50 paired differences. With subject-level folds of N ≈ 60, n₂/n₁ ≈ 12/48 = 1/4.
- Correction factor: 1/50 + 1/4 = 0.27, vs naive 1/50 = 0.02. The naive standard error is too small by √(0.27/0.02) ≈ 3.67×. Use df = 49.
- With unequal fold sizes (e.g., N = 63), use the average n₂/n₁, or simply ρ = 1/k as baycomp does (B3).

### Gaps
- The calibrated-df recommendation is unverified.

---

## B3. Benavoli, Corani, Demšar & Zaffalon (2017), Bayesian correlated t-test with ROPE, and baycomp

### Takeaway
The Bayesian correlated t-test models the k·r CV differences as a common mean plus equicorrelated Gaussian noise with ρ = n_test/n_total. Under a matching prior, the posterior of the mean difference is a Student-t with the Nadeau–Bengio-corrected scale. Adding a region of practical equivalence (ROPE) yields three posterior probabilities: left better, practically equivalent, right better. Decisions are made at a 0.95 threshold, so practical equivalence can be positively established. baycomp implements this as `two_on_single(x, y, rope, runs)`.

### Cited Findings
- **Citation:** A. Benavoli, G. Corani, J. Demšar, M. Zaffalon, "Time for a change: a tutorial for comparing multiple classifiers through Bayesian analysis", JMLR 18(77):1–36 (2017). — [JMLR](https://jmlr.org/papers/v18/16-305.html)
- **Frequentist correlated t-test (Eqs. 1–3):** t(x, μ) = (x̄ − μ) / √( σ̂² (1/n + ρ/(1−ρ)) ) = (x̄ − μ) / √( σ̂² (1/n + n_te/n_tr) ), distributed as St(x̄; n − 1, μ, (1/n + ρ/(1−ρ)) σ̂²), with p = 2(1 − T_{n−1}(|t(x, 0)|)). Here ρ = n_te/n_tot, the heuristic of Nadeau & Bengio, because "the correlation cannot be estimated from data… there is no unbiased estimator". Worked example: x̄ = −0.0194, σ̂ = 0.01583, ρ = 1/10, n = 100 (10 runs of 10-fold), t = −3.52, p ≈ 0.001. — [JMLR PDF](https://jmlr.org/papers/v18/16-305.html)
- **Bayesian correlated t-test (Eqs. 4–6):**
  - Model: x = 1μ + v, v ~ MVN(0, Σ), with Σ_ii = σ² and Σ_ij = σ²ρ. "the maximum likelihood estimate of ρ is ρ̂ = 0 regardless the observations… ρ is not identifiable", so ρ = n_te/n_tot is used.
  - Prior: Normal-Gamma, with the matching prior {μ₀ = 0, k₀ → ∞, a = −1/2, b = 0}.
  - Posterior: p(μ | x) = St(μ; n − 1, x̄, (1/n + ρ/(1−ρ)) σ̂²) (Eq. 6), numerically equal to the frequentist test's distribution, but interpreted as a probability about μ.
  — [JMLR PDF](https://jmlr.org/papers/v18/16-305.html)
- **ROPE:** "it is sensible to define that two classifiers whose mean difference of accuracies is less that 1% are practically equivalent. The interval [−0.01, 0.01] thus defines a region of practical equivalence (rope)". P(left) = ∫ over (−∞, −0.01), P(rope) = ∫ over [−0.01, 0.01], P(right) = ∫ over (0.01, ∞). Decision rule: declare a winner or equivalence when the corresponding probability exceeds 0.95; otherwise "no decision". — [JMLR PDF](https://jmlr.org/papers/v18/16-305.html)
- **Critique of NHST-based multiple-comparison corrections:** "the correction factor depends on the way the analyst intends to conduct the comparison… two analysts can draw different conclusions from the same data". For issues with mean-rank post-hoc tests they point to Benavoli et al. (2016), "Should we really use post-hoc tests based on mean-ranks?", JMLR 17(5):1–10. — [JMLR PDF](https://jmlr.org/papers/v18/16-305.html)
- **Multiple datasets:** a hierarchical Bayesian model (Corani et al.) and a Bayesian signed-rank test. — [baycomp docs](https://baycomp.readthedocs.io/en/latest/functions.html)
- **baycomp API:** `baycomp.two_on_single(x, y, rope=0, runs=1, *, names=None, plot=False)` "Compute probabilities using a Bayesian correlated t-test". It returns (p_left, p_rope, p_right) if rope > 0, else (p_left, p_right). "runs: the number of repetitions of cross validation". "The test assumes that the classifiers were evaluated using cross validation". `two_on_multiple` switches to a signed-ranks test (1-D input) or a hierarchical model (2-D input). — [baycomp docs](https://baycomp.readthedocs.io/en/latest/functions.html)
- **baycomp implementation (`CorrelatedTTest.compute_statistics`):** `diff = y - x; n = len(diff); nfolds = n / runs; var = np.var(diff, ddof=1); var *= 1 / n + 1 / (nfolds - 1)  # Nadeau-Bengio's correction; return mean, var, n - 1`. So ρ/(1−ρ) = 1/(k−1), i.e., ρ = 1/k, which equals n_test/n_total for equal folds. — [baycomp source, single.py](https://github.com/janezd/baycomp/blob/master/baycomp/single.py)

### Inferences (applied to our design)
- Call `two_on_single(acc_quantum, acc_classical, rope=δ, runs=10)` with the 50 per-fold scores, ordered consistently and paired by identical splits. The posterior is St(μ; 49, x̄, (1/50 + 1/4) σ̂²).
- **ROPE width:** with about 12 test subjects per fold, per-fold accuracy moves in steps of 1/12 ≈ 0.083. A ROPE of ±0.01 (Benavoli's default for large UCI datasets) is unattainable at our n: P(rope) can never exceed 0.95 given the posterior widths in B8. Pre-specify a clinically or practically motivated ROPE (e.g., ±0.02 to ±0.05 balanced accuracy) and report sensitivity to it.
- The CV mean differences across five tasks are not independent datasets in Demšar's sense if subjects overlap across tasks (see B4).

### Gaps
- None.

---

## B4. Demšar (2006): Friedman + Nemenyi and critical difference diagrams, and when not to use them

### Takeaway
Friedman/Iman–Davenport with Nemenyi post-hoc tests (and CD diagrams) compare k algorithms over N independent datasets, treating each dataset as one independent observation. They are not a test for the folds of one dataset, and with N ≈ 5 tasks the tests have little power.

### Cited Findings
- **Citation:** J. Demšar, "Statistical comparisons of classifiers over multiple data sets", JMLR 7:1–30 (2006). — [JMLR](https://jmlr.org/papers/v7/demsar06a.html)
- **Unit of analysis:** "In our task, multiple resampling from each data set is used only to assess the performance score and not its variance. The sources of the variance are the differences in performance over (independent) data sets and not on (usually dependent) samples… Since running the algorithms on multiple data sets naturally gives a sample of independent measurements, such comparisons are even simpler than comparisons on a single data set" (§3). — [JMLR PDF](https://jmlr.org/papers/v7/demsar06a.html)
- **Friedman:** χ²_F = (12N / (k(k+1))) [ Σ_j R_j² − k(k+1)²/4 ], with R_j = (1/N) Σ_i r_i^j, distributed as χ² with k − 1 df "when N and k are big enough (as a rule of a thumb, N > 10 and k > 5)". Iman–Davenport: F_F = (N − 1)χ²_F / (N(k − 1) − χ²_F), which follows F with (k − 1, (k − 1)(N − 1)) df. — [JMLR PDF](https://jmlr.org/papers/v7/demsar06a.html)
- **Nemenyi:** CD = q_α √(k(k+1)/(6N)). q₀.₀₅ = 1.960, 2.343, 2.569, 2.728, 2.850, 2.949, 3.031, 3.102, 3.164 for k = 2…10 (Table 5a). — [JMLR PDF](https://jmlr.org/papers/v7/demsar06a.html)
- **Critique:** in a mean-rank post-hoc test, the outcome of a pairwise comparison depends on the other algorithms in the pool. — [Benavoli et al. 2017 citing Benavoli, Corani & Mangili 2016](https://jmlr.org/papers/v18/16-305.html)

### Inferences
- Do not compute Friedman/Nemenyi over the 50 folds of one task. Folds are dependent, which violates Demšar's independent-dataset premise.
- Across tasks (e.g., 3–6 binary EEG tasks), N is below Demšar's N > 10 rule of thumb. If the tasks share subjects (e.g., the same controls in AD-vs-HC and FTD-vs-HC), the "datasets" are not independent either. A CD diagram can be shown descriptively, but inference should be per task (B2/B3), with multiplicity control (B7).

### Gaps
- None.

---

## B5. Dietterich (1998), 5×2cv and McNemar; DeLong et al. (1988), AUC comparison

### Takeaway
Dietterich showed that the resampled t-test and the difference-of-proportions test can have unacceptable Type I error. He recommended McNemar's test for algorithms run once, and 5×2cv for algorithms that can be run 10 times. DeLong's test compares correlated AUCs on the same cases. Both assume a single fixed test set (or pooled out-of-fold predictions), not repeated-CV dependence.

### Cited Findings
- **Citation:** T. G. Dietterich, "Approximate statistical tests for comparing supervised classification learning algorithms", Neural Computation 10(7):1895–1923 (1998), DOI 10.1162/089976698300017197. The author's preprint was read. — [author PDF](https://web.engr.oregonstate.edu/~tgd/publications/dietterich-approximate-statistical-tests-nc1998.pdf)
- **Abstract:** "Two widely-used statistical tests are shown to have high probability of Type I error in certain situations and should never be used". These are the difference-of-two-proportions test and the paired t-test on random train/test splits. The 10-fold cross-validated t-test "exhibits somewhat elevated probability of Type I error". "McNemar's test, is shown to have low Type I error… 5x2cv… also has acceptable Type I error". The cross-validated t-test is the most powerful, and 5×2cv is slightly more powerful than McNemar. "For algorithms that can be executed only once, McNemar's test is the only test with acceptable Type I error. For algorithms that can be executed ten times, the 5x2cv test is recommended". — [author PDF](https://web.engr.oregonstate.edu/~tgd/publications/dietterich-approximate-statistical-tests-nc1998.pdf)
- **McNemar (§3.1):** with discordant counts n₀₁ and n₁₀, the statistic (|n₀₁ − n₁₀| − 1)² / (n₀₁ + n₁₀) is approximately χ²₁; reject if it exceeds 3.841459. Caveat: "it does not directly measure variability due to the choice of the training set or the internal randomness of the learning algorithm". The paper notes that exact versions exist for small samples. — [author PDF](https://web.engr.oregonstate.edu/~tgd/publications/dietterich-approximate-statistical-tests-nc1998.pdf)
- **DeLong et al.:** E. R. DeLong, D. M. DeLong, D. L. Clarke-Pearson, Biometrics 44(3):837–845 (1988), DOI 10.2307/2531595. A nonparametric comparison of correlated AUCs that uses generalized U-statistic theory to estimate the covariance matrix. Primary text not accessed (UNVERIFIED beyond the bibliographic record and secondary descriptions). — [bibliographic record](https://scholars.duke.edu/publication/712661)

### Inferences
- McNemar and DeLong can be applied to pooled out-of-fold subject-level predictions from a single CV repetition (each subject predicted once), as a secondary analysis. They ignore training-set variability (Dietterich's caveat), so they should not be the primary test.
- 5×2cv is a poor fit here: 2-fold CV trains on about 30 subjects, and its replicability is low (B2).

### Gaps
- DeLong's exact variance formula was not transcribed from the primary source.

---

## B6. Permutation tests: Ojala & Garriga (2010) and Phipson & Smyth (2010)

### Takeaway
Label-permutation tests (Test 1) check whether a classifier found real class structure. Feature-permutation-within-class tests (Test 2) check whether it exploits feature dependencies. The p-value must be (b + 1)/(m + 1), which is never zero. The whole CV pipeline, including tuning, must be repeated inside each permutation.

### Cited Findings
- **Ojala & Garriga:** M. Ojala, G. C. Garriga, "Permutation tests for studying classifier performance", JMLR 11:1833–1863 (2010). — [JMLR](https://jmlr.org/papers/v11/ojala10a.html)
- **Definition 1:** p = ( |{D' ∈ D̂ : e(f, D') ≤ e(f, D)}| + 1 ) / (k + 1), over k randomized datasets D' with error e. — [JMLR PDF](https://jmlr.org/papers/v11/ojala10a.html)
- **Test 1 (permute labels):** D' = {(X_i, π(y)_i)}. Null: no connection between data and labels. — [JMLR PDF](https://jmlr.org/papers/v11/ojala10a.html)
- **Test 2 (permute data columns per class):** null is class-conditional feature independence, p(X | y) = ∏ p(X^j | y). "the restricted permutation test clearly reveals whether the classifier exploits the interdependency between the features" (abstract). — [JMLR PDF](https://jmlr.org/papers/v11/ojala10a.html)
- **Phipson & Smyth:** B. Phipson, G. K. Smyth, "Permutation p-values should never be zero: calculating exact p-values when permutations are randomly drawn", Statistical Applications in Genetics and Molecular Biology 9(1), Article 39 (2010), DOI 10.2202/1544-6115.1585. Published p-values are "often computed incorrectly, understated by about 1/m". "the exact permutation p-value is p_u = (b + 1)/(m + 1)", where b is the number of permutations at least as extreme. P(p̂ ≤ α) is "never less than 1/(m + 1)". — [arXiv reprint 1603.05766](https://arxiv.org/abs/1603.05766)

### Inferences
- For "model vs chance", permute diagnosis labels at the subject level, keeping all epochs or features of a subject together. With m = 1,000 the minimum p is 1/1,001.
- For "quantum vs classical", a paired permutation (sign-flip) test of per-fold differences is not valid, because the folds are dependent. A valid exchangeability scheme instead randomly swaps the two models' out-of-fold predictions per subject within each repetition. That is my own design suggestion, not from the sources. Use it only as a sensitivity analysis.
- Test 2 is interesting for the quantum question: entangling feature maps are meant to capture feature interactions. If a quantum model's accuracy survives within-class column permutation, it is not exploiting interactions (an inference).

### Gaps
- Computational cost of nested CV × permutations for quantum kernels is not addressed in the sources.

---

## B7. Small-sample CV error bars, subject-level splitting, cluster bootstrap: Varoquaux (2018), Bates et al. (2024), Combrisson & Jerbi (2015), Saeb et al. (2017), Field & Welsh (2007)

### Takeaway
With about 100 samples, CV accuracy carries about ±10% error bars, and the standard error across folds underestimates them. For our n of 50–65 subjects, the uncertainty is larger still. Naive CV confidence intervals undercover, and nested CV fixes this. The chance-level threshold for n = 60 at p < 0.05 is above 60%. Splits must be subject-wise. For CIs, resample subjects (clusters), not epochs.

### Cited Findings
- **Varoquaux:** G. Varoquaux, "Cross-validation failure: small sample sizes lead to large error bars", NeuroImage 180:68–77 (2018), arXiv:1706.07581. Journal volume and pages are from memory and UNVERIFIED (the arXiv record lists no DOI).
  - "sample sizes of many neuroimaging studies inherently lead to large error bars, eg ±10% for 100 samples. The standard error across folds strongly underestimates them" (abstract).
  - 5th–95th percentile bounds "extends at least 10% both ways, regardless of the cross-validation strategy".
  - Binomial best case: "With 100 tosses, associated confidence bounds lie ±7% away from the true accuracy".
  - Standard-error formulas "underestimate confidence bounds by a factor of 0.7 in the best case".
  - "50 repeated splits of 20% of the data yields slightly smaller error bars than leave one out… but will not fix the problem of large error bars".
  - A permuted-label fMRI demo with about 50 pipelines gave chance-level scores as high as 57% (6 sessions, n ≈ 108) and 71% (4 sessions, n ≈ 72), illustrating "vibration" effects.
  — [arXiv](https://arxiv.org/abs/1706.07581)
- **Bates, Hastie & Tibshirani:** S. Bates, T. Hastie, R. Tibshirani, "Cross-validation: what does it estimate and how well does it do it?", JASA (2024), DOI 10.1080/01621459.2023.2197686, arXiv:2104.00673. CV estimates "the average prediction error of models fit on other unseen training sets drawn from the same population", not the error of the model at hand. "the standard confidence intervals for prediction error derived from cross-validation may have coverage far below the desired level… We introduce a nested cross-validation scheme to estimate this variance more accurately". — [arXiv](https://arxiv.org/abs/2104.00673)
- **Combrisson & Jerbi:** E. Combrisson, K. Jerbi, "Exceeding chance level by chance: the caveat of theoretical chance levels in brain signal classification and statistical assessment of decoding accuracy", Journal of Neuroscience Methods 250:126–136 (2015).
  - Threshold: St(α) = binoinv(1 − α, n, 1/c) × 100/n.
  - Table 1, 2 classes, minimum accuracy at p < 0.05 / 0.01: n = 40: 62.5% / 67.5%; n = 60: 60.0% / 65.0%; n = 80: 58.7% / 62.5%; n = 100: 58.0% / 62.0%.
  - The paper's in-text example for n = 40 quotes 70.0%; I did not capture which α was used there.
  — [author PDF](https://etiennecmb.github.io/pdf/combrisson2015exceeding.pdf)
- **Saeb et al.:** "The need to approximate the use-case in clinical machine learning", GigaScience (2017), DOI 10.1093/gigascience/gix019 (full text not accessed; summary from records). The paper argues that subject-wise CV mirrors "diagnosis in newly recruited subjects", while record-wise CV has no such interpretation. Little et al.'s commentary (GigaScience 2017, gix020) disputes that subject-wise CV fully fixes clustered-data issues. — [Little et al. commentary, PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5441396/)
- **Field & Welsh:** C. A. Field, A. H. Welsh, "Bootstrapping clustered data", JRSS B 69(3):369–390 (2007), DOI 10.1111/j.1467-9868.2007.00593.x. Per the abstract record, consistency depends on the model: "the cluster bootstrap yields consistent variance estimates under the random-effect model". Primary text not accessed (UNVERIFIED wording). — [RePEc record](https://ideas.repec.org/a/bla/jorssb/v69y2007i3p369-390.html)

### Inferences (applied to our design)
- **Exact binomial check (scipy):** the minimum number correct for one-sided p ≤ 0.05 against 50% is 32/50 (64.0%), 35/55 (63.6%), 37/60 (61.7%) and 40/65 (61.5%). Combrisson's 60.0% for n = 60 is the binoinv quantile that must be exceeded, which is consistent. This binomial threshold assumes independent predictions and is optimistic for CV, so use permutation tests (B6) for chance-level claims.
- **CI construction:** pool out-of-fold predictions per repetition and compute subject-level balanced accuracy. Bootstrap subjects with replacement, keeping every epoch of a subject together, stratified by class, and average across the 10 repetitions. Nested CV for model selection is mandatory so the outer estimate is not contaminated by tuning (Bates; Varoquaux's "vibration").
- **Error-bar expectation:** extrapolating Varoquaux's ±10% at n = 100 (binomial ±7%) roughly by 1/√n gives about ±12–14% for n = 50–65, and Varoquaux shows CV is worse than binomial. Differences between models of a few percentage points are therefore not resolvable.

### Gaps
- No primary text read for Saeb et al. or Field & Welsh.
- No source found that specifically validates the cluster bootstrap for repeated-CV accuracy differences. This combination is my design inference.

---

## B8. Multiple comparisons (Holm 1979; Benjamini–Hochberg 1995) and power / minimum detectable effect with small n

### Takeaway
Use Holm (family-wise error rate) for the small set of pre-registered confirmatory contrasts (each quantum model vs the best-tuned classical baseline, per task), and BH (false discovery rate) for exploratory sweeps. I found no dedicated published power formula for comparing classifiers under repeated CV with tiny n. A minimum detectable effect derived from the corrected test shows that only large differences, of roughly 10–20 percentage points, are detectable.

### Cited Findings
- **Holm (UNVERIFIED primary):** S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of Statistics 6(2):65–70 (1979). Standard statement: order p-values p₍₁₎ ≤ … ≤ p₍m₎ and reject H₍ᵢ₎ while p₍ᵢ₎ ≤ α/(m − i + 1), stopping at the first failure. This controls FWER under arbitrary dependence. Ojala & Garriga cite Holm (1979) for multiple permutation tests. — [Ojala & Garriga 2010](https://jmlr.org/papers/v11/ojala10a.html)
- **Benjamini–Hochberg (UNVERIFIED primary):** Y. Benjamini, Y. Hochberg, "Controlling the false discovery rate: a practical and powerful approach to multiple testing", JRSS B 57(1):289–300 (1995), DOI 10.1111/j.2517-6161.1995.tb02031.x. Standard statement: find the largest i with p₍ᵢ₎ ≤ (i/m) q and reject H₍₁₎…H₍ᵢ₎. FDR control is guaranteed under independence or positive regression dependence (the latter from a later paper by Benjamini & Yekutieli 2001, not read).
- **Bayesian view:** NHST corrections inherit the problem that "the correction factor depends on the way the analyst intends to conduct the comparison". The ROPE posterior probabilities are not "corrected". — [Benavoli et al. 2017](https://jmlr.org/papers/v18/16-305.html)
- **Power-related evidence:**
  - Dietterich: the CV t-test is most powerful but has elevated Type I error. 5×2cv is slightly more powerful than McNemar. — [Dietterich 1998](https://web.engr.oregonstate.edu/~tgd/publications/dietterich-approximate-statistical-tests-nc1998.pdf)
  - The corrected resampled t-test "does not suffer from high Type II error" (citing Nadeau & Bengio). — [Bouckaert & Frank 2004](https://researchcommons.waikato.ac.nz/handle/10289/1451)
  - Varoquaux's error bars imply low power at n ≈ 100. — [Varoquaux](https://arxiv.org/abs/1706.07581)

### Inferences (my calculation, not from a source)
- **Approximate MDE for the corrected repeated-CV t-test (k = 5, r = 10, df = 49, two-sided α = 0.05, power 0.80):** MDE ≈ (t₀.₉₇₅,₄₉ + t₀.₈₀,₄₉) × √(1/50 + 1/4) × σ_d = (2.0096 + 0.849) × 0.5196 × σ_d ≈ 1.486 σ_d. Here σ_d is the SD of the per-fold accuracy differences between the two models.
  - σ_d = 0.05 → MDE ≈ 7.4 pp.
  - σ_d = 0.08 → MDE ≈ 11.9 pp.
  - σ_d = 0.10 → MDE ≈ 14.9 pp.
  - σ_d = 0.12 → MDE ≈ 17.8 pp.
  With 12-subject test folds, single-fold accuracy moves in steps of 8.3 pp, so σ_d of 0.08–0.12 is plausible. Estimate σ_d from pilot or classical-only runs and report the MDE alongside every "no significant difference" result. Absence of significance is not evidence of equivalence; the ROPE (B3) is the tool for equivalence.
- Holm over m confirmatory contrasts raises the effective t threshold. For example, m = 4 → α/4 = 0.0125 for the smallest p, so t₀.₉₉₃₇₅,₄₉ ≈ 2.6 and the MDE grows by about 20%. Keep the confirmatory family small and pre-registered.

### Gaps
- I found no peer-reviewed power-analysis method specifically for comparing two classifiers under repeated k-fold CV with n < 100 beyond the above.
- Holm and BH primary texts were not accessed (formulas are the standard statements).

---

## Design checklist

### Fair classical-vs-quantum comparison
1. **Same splits, same pipeline.** Every model (quantum and classical) is evaluated on identical subject-level outer folds (5 folds × 10 repetitions, same seeds), with identical preprocessing and feature selection fitted inside each training fold. Paired designs are what the corrected tests assume. — [Bouckaert & Frank 2004](https://researchcommons.waikato.ac.nz/handle/10289/1451); [Saeb et al. 2017 via commentary](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5441396/)
2. **Equal tuning effort.** Comparable grid sizes and the same inner-CV protocol and metric for all models. Report every configuration tried, not only the best quantum one, to avoid positivity bias. — [Bowles et al. 2024 §I.1, §IV](https://arxiv.org/html/2403.07059)
3. **Strong classical baselines.** At minimum: RBF-SVM (C, γ tuned), logistic regression or a linear SVM, and an MLP or tree ensemble, as Bowles et al. found that out-of-the-box classical models systematically won. Huang et al. recommend comparing against "a suite of optimized classical ML models". — [Bowles et al.](https://arxiv.org/html/2403.07059); [Huang et al. 2021](https://arxiv.org/abs/2011.01938)
4. **Matched "de-quantized" controls.** (a) A separable (no-entanglement) version of each quantum kernel and of the VQC. (b) For the VQC, a classical Fourier/RFF model over the same frequency spectrum. (c) Optionally a classical surrogate. — [Bowles et al. Conclusion](https://arxiv.org/html/2403.07059); [Schuld, Sweke & Meyer 2021](https://arxiv.org/abs/2008.08605); [Landman et al. 2023](https://arxiv.org/abs/2210.13200); [Schreiber et al. 2023](https://arxiv.org/abs/2206.11740); [Sweke et al. 2025](https://arxiv.org/abs/2309.11647)
5. **Tune quantum-kernel bandwidth.** Use a λ/c input scaling for IQP/ZZ (log grid, e.g., 0.01–1), and γ and t for PQK. Never fix the scale at 1. — [Shaydulin & Wild 2022](https://arxiv.org/abs/2111.05451); [Canatar et al. 2023](https://arxiv.org/abs/2206.06686)
6. **State the exact feature map.** Specify Havlíček (π − x_i)(π − x_j) vs x_i·x_j products, the input range, the number of repetitions, and the connectivity. — [Havlíček et al. 2019](https://arxiv.org/abs/1804.11326); [Huang et al. Appendix L](https://arxiv.org/abs/2011.01938)
7. **Diagnose concentration.** Report the mean and variance of off-diagonal kernel values per configuration and qubit count, and compare them with the shot-noise variance k(1−k)/R. — [Thanasilp et al. 2024](https://arxiv.org/abs/2208.11060)
8. **Prefer compute-uncompute over the SWAP test** for fidelity kernels in simulation and hardware: it has lower variance at small k and is unbiased. Run a finite-shot sensitivity analysis (e.g., R ∈ {10², 10³, 10⁴}). Repair a non-PSD Gram matrix only by a documented method. — [Havlíček et al.](https://arxiv.org/abs/1804.11326); [Thanasilp et al. Props. 1–2](https://arxiv.org/abs/2208.11060); [Hubregtsen et al. 2022](https://arxiv.org/abs/2105.02276)
9. **Compute the geometric difference** g(K^RBF‖K^Q) (trace-normalized, regularized per Eq. F19) as a label-free check of whether advantage is possible. g ≪ √N means classical is guaranteed competitive. — [Huang et al. 2021, Eq. 5, F19](https://arxiv.org/abs/2011.01938)
10. **VQC trainability hygiene.** Use a local observable, shallow depth, and trainable input scaling (re-uploading weights). Report the number of layers (it sets the Fourier degree). — [Cerezo et al. 2021](https://arxiv.org/abs/2001.00550); [Pérez-Salinas et al. 2020](https://arxiv.org/abs/1907.02085); [Bowles et al. §VI.2](https://arxiv.org/html/2403.07059)
11. **Frame claims modestly.** Pose comparisons as equivalence or non-inferiority plus characterization, not "advantage". — [Schuld & Killoran 2022](https://arxiv.org/abs/2203.01340); [Bowles et al.](https://arxiv.org/html/2403.07059)

### Statistical analysis
12. **Primary metric** is subject-level balanced accuracy (or AUC), computed per outer fold. The unit of analysis is the subject, never the epoch. — [Saeb et al. 2017 via commentary](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5441396/); [Varoquaux 2018](https://arxiv.org/abs/1706.07581)
13. **Nested CV for selection.** Hyperparameters are tuned only in inner CV. The outer folds provide the estimate and its variance. — [Bates et al. 2024](https://arxiv.org/abs/2104.00673); [Varoquaux 2018](https://arxiv.org/abs/1706.07581)
14. **Primary frequentist test** is the corrected repeated k-fold CV t-test: t = m̄/√((1/(k·r) + n₂/n₁) σ̂²) with df = k·r − 1. Here that is 1/50 + 1/4 = 0.27, df = 49. Never use the naive paired t-test over folds; it underestimates the SE by about 3.7×. — [Bouckaert & Frank 2004 §3.3](https://researchcommons.waikato.ac.nz/handle/10289/1451); [Nadeau & Bengio NIPS 1999](https://papers.nips.cc/paper/1661-inference-for-the-generalization-error); [Bengio & Grandvalet 2004](https://jmlr.org/papers/v5/grandvalet04a.html)
15. **Primary Bayesian analysis** is the Bayesian correlated t-test, `baycomp.two_on_single(x, y, rope=δ, runs=10)`. Its posterior is St(μ; 49, x̄, (1/50 + 1/4) σ̂²). Report P(left), P(rope), P(right) with a 0.95 decision threshold. Pre-register δ (e.g., 0.02–0.05 balanced accuracy, given the 1/12 granularity per fold). — [Benavoli et al. 2017 Eq. 6](https://jmlr.org/papers/v18/16-305.html); [baycomp source](https://github.com/janezd/baycomp/blob/master/baycomp/single.py)
16. **Chance-level claims** use subject-level label-permutation tests (Ojala Test 1), with the full nested pipeline rerun on each permutation, m ≥ 1,000, and p = (b + 1)/(m + 1). The binomial threshold (more than 60% at n = 60, p < 0.05) is only a reference. — [Ojala & Garriga 2010](https://jmlr.org/papers/v11/ojala10a.html); [Phipson & Smyth 2010](https://arxiv.org/abs/1603.05766); [Combrisson & Jerbi 2015](https://etiennecmb.github.io/pdf/combrisson2015exceeding.pdf)
17. **Optional interaction test.** Ojala Test 2 (within-class feature permutation) checks whether entangling maps actually exploit feature interactions. — [Ojala & Garriga 2010](https://jmlr.org/papers/v11/ojala10a.html)
18. **Confidence intervals** come from a stratified subject (cluster) bootstrap of pooled out-of-fold predictions per repetition, averaged over repetitions. Do not report the SD or SE across folds as a CI. — [Varoquaux 2018](https://arxiv.org/abs/1706.07581); [Field & Welsh 2007 (UNVERIFIED)](https://ideas.repec.org/a/bla/jorssb/v69y2007i3p369-390.html); [Bates et al. 2024](https://arxiv.org/abs/2104.00673)
19. **Secondary single-test-set analyses** (McNemar on pooled predictions; DeLong for AUC) are clearly labelled as ignoring training-set variability. Avoid 5×2cv here (2-fold training on about 30 subjects; low replicability). — [Dietterich 1998](https://web.engr.oregonstate.edu/~tgd/publications/dietterich-approximate-statistical-tests-nc1998.pdf); [DeLong et al. 1988 (UNVERIFIED)](https://scholars.duke.edu/publication/712661); [Bouckaert & Frank 2004](https://researchcommons.waikato.ac.nz/handle/10289/1451)
20. **No Friedman/Nemenyi over folds.** Across tasks, use them only descriptively, since there are fewer than 10 datasets and subjects may be shared. — [Demšar 2006 §3](https://jmlr.org/papers/v7/demsar06a.html); [Benavoli et al. 2017](https://jmlr.org/papers/v18/16-305.html)
21. **Multiplicity.** Apply Holm to the pre-registered confirmatory family (each quantum model vs the best classical baseline, per task). Apply BH (q = 0.05) to exploratory sweeps (feature maps × bandwidths × tasks). — [Holm 1979 (UNVERIFIED)](https://jmlr.org/papers/v11/ojala10a.html); [Benjamini & Hochberg 1995 (UNVERIFIED)](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
22. **Report the MDE.** With df = 49 and factor 0.27, MDE ≈ 1.49 σ_d (80% power, α = 0.05), i.e., about 12–18 pp for σ_d of 0.08–0.12. "Non-significant" must be read against it, and equivalence is assessed only via the ROPE. — derived from [Bouckaert & Frank 2004](https://researchcommons.waikato.ac.nz/handle/10289/1451) (my calculation)
23. **Report everything.** Per-fold scores for all 50 folds, all configurations, seeds, shot counts and kernel matrices, so others can re-run the tests. Positivity bias and pipeline "vibration" are the main threats at this n. — [Bowles et al.](https://arxiv.org/html/2403.07059); [Varoquaux 2018](https://arxiv.org/abs/1706.07581)

---

## BibTeX

```bibtex
@article{bowles2024better,
  title   = {Better than classical? The subtle art of benchmarking quantum machine learning models},
  author  = {Bowles, Joseph and Ahmed, Shahnawaz and Schuld, Maria},
  journal = {arXiv preprint arXiv:2403.07059},
  year    = {2024},
  eprint  = {2403.07059},
  archivePrefix = {arXiv},
  doi     = {10.48550/arXiv.2403.07059}
}
@article{thanasilp2024exponential,
  title   = {Exponential concentration in quantum kernel methods},
  author  = {Thanasilp, Supanut and Wang, Samson and Cerezo, M. and Holmes, Zo{\"e}},
  journal = {Nature Communications},
  volume  = {15},
  pages   = {5200},
  year    = {2024},
  doi     = {10.1038/s41467-024-49287-w},
  eprint  = {2208.11060},
  archivePrefix = {arXiv}
}
@article{shaydulin2022importance,
  title   = {Importance of kernel bandwidth in quantum machine learning},
  author  = {Shaydulin, Ruslan and Wild, Stefan M.},
  journal = {Physical Review A},
  volume  = {106},
  pages   = {042407},
  year    = {2022},
  doi     = {10.1103/PhysRevA.106.042407},
  eprint  = {2111.05451},
  archivePrefix = {arXiv}
}
@article{canatar2023bandwidth,
  title   = {Bandwidth enables generalization in quantum kernel models},
  author  = {Canatar, Abdulkadir and Peters, Evan and Pehlevan, Cengiz and Wild, Stefan M. and Shaydulin, Ruslan},
  journal = {Transactions on Machine Learning Research},
  year    = {2023},
  note    = {Venue per search results; arXiv:2206.06686},
  eprint  = {2206.06686},
  archivePrefix = {arXiv}
}
@article{slattery2023numerical,
  title   = {Numerical evidence against advantage with quantum fidelity kernels on classical data},
  author  = {Slattery, Lucas and Shaydulin, Ruslan and Chakrabarti, Shouvanik and Pistoia, Marco and Khairy, Sami and Wild, Stefan M.},
  journal = {Physical Review A},
  volume  = {107},
  pages   = {062417},
  year    = {2023},
  doi     = {10.1103/PhysRevA.107.062417},
  eprint  = {2211.16551},
  archivePrefix = {arXiv}
}
@article{huang2021power,
  title   = {Power of data in quantum machine learning},
  author  = {Huang, Hsin-Yuan and Broughton, Michael and Mohseni, Masoud and Babbush, Ryan and Boixo, Sergio and Neven, Hartmut and McClean, Jarrod R.},
  journal = {Nature Communications},
  volume  = {12},
  pages   = {2631},
  year    = {2021},
  doi     = {10.1038/s41467-021-22539-9},
  eprint  = {2011.01938},
  archivePrefix = {arXiv}
}
@article{havlicek2019supervised,
  title   = {Supervised learning with quantum-enhanced feature spaces},
  author  = {Havl{\'\i}{\v{c}}ek, Vojt{\v{e}}ch and C{\'o}rcoles, Antonio D. and Temme, Kristan and Harrow, Aram W. and Kandala, Abhinav and Chow, Jerry M. and Gambetta, Jay M.},
  journal = {Nature},
  volume  = {567},
  pages   = {209--212},
  year    = {2019},
  doi     = {10.1038/s41586-019-0980-2},
  eprint  = {1804.11326},
  archivePrefix = {arXiv}
}
@article{schuld2021effect,
  title   = {Effect of data encoding on the expressive power of variational quantum-machine-learning models},
  author  = {Schuld, Maria and Sweke, Ryan and Meyer, Johannes Jakob},
  journal = {Physical Review A},
  volume  = {103},
  pages   = {032430},
  year    = {2021},
  doi     = {10.1103/PhysRevA.103.032430},
  eprint  = {2008.08605},
  archivePrefix = {arXiv}
}
@article{perezsalinas2020data,
  title   = {Data re-uploading for a universal quantum classifier},
  author  = {P{\'e}rez-Salinas, Adri{\'a}n and Cervera-Lierta, Alba and Gil-Fuster, Elies and Latorre, Jos{\'e} I.},
  journal = {Quantum},
  volume  = {4},
  pages   = {226},
  year    = {2020},
  doi     = {10.22331/q-2020-02-06-226},
  eprint  = {1907.02085},
  archivePrefix = {arXiv}
}
@inproceedings{landman2023classically,
  title     = {Classically approximating variational quantum machine learning with random {F}ourier features},
  author    = {Landman, Jonas and Thabet, Slimane and Dalyac, Constantin and Mhiri, Hela and Kashefi, Elham},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2023},
  eprint    = {2210.13200},
  archivePrefix = {arXiv}
}
@article{schreiber2023classical,
  title   = {Classical surrogates for quantum learning models},
  author  = {Schreiber, Franz J. and Eisert, Jens and Meyer, Johannes Jakob},
  journal = {Physical Review Letters},
  volume  = {131},
  pages   = {100803},
  year    = {2023},
  doi     = {10.1103/PhysRevLett.131.100803},
  eprint  = {2206.11740},
  archivePrefix = {arXiv}
}
@article{sweke2025potential,
  title   = {Potential and limitations of random {F}ourier features for dequantizing quantum machine learning},
  author  = {Sweke, Ryan and Recio-Armengol, Erik and Jerbi, Sofiene and Gil-Fuster, Elies and Fuller, Bryce and Eisert, Jens and Meyer, Johannes Jakob},
  journal = {Quantum},
  volume  = {9},
  pages   = {1640},
  year    = {2025},
  doi     = {10.22331/q-2025-02-20-1640},
  eprint  = {2309.11647},
  archivePrefix = {arXiv}
}
@article{mcclean2018barren,
  title   = {Barren plateaus in quantum neural network training landscapes},
  author  = {McClean, Jarrod R. and Boixo, Sergio and Smelyanskiy, Vadim N. and Babbush, Ryan and Neven, Hartmut},
  journal = {Nature Communications},
  volume  = {9},
  pages   = {4812},
  year    = {2018},
  doi     = {10.1038/s41467-018-07090-4},
  eprint  = {1803.11173},
  archivePrefix = {arXiv}
}
@article{cerezo2021cost,
  title   = {Cost function dependent barren plateaus in shallow parametrized quantum circuits},
  author  = {Cerezo, M. and Sone, Akira and Volkoff, Tyler and Cincio, Lukasz and Coles, Patrick J.},
  journal = {Nature Communications},
  volume  = {12},
  pages   = {1791},
  year    = {2021},
  doi     = {10.1038/s41467-021-21728-w},
  eprint  = {2001.00550},
  archivePrefix = {arXiv}
}
@article{larocca2025review,
  title   = {Barren plateaus in variational quantum computing},
  author  = {Larocca, Mart{\'\i}n and Thanasilp, Supanut and Wang, Samson and Sharma, Kunal and Biamonte, Jacob and Coles, Patrick J. and Cincio, Lukasz and McClean, Jarrod R. and Holmes, Zo{\"e} and Cerezo, M.},
  journal = {Nature Reviews Physics},
  volume  = {7},
  pages   = {174--189},
  year    = {2025},
  doi     = {10.1038/s42254-025-00813-9},
  eprint  = {2405.00781},
  archivePrefix = {arXiv},
  note    = {arXiv title: A Review of Barren Plateaus in Variational Quantum Computing}
}
@article{schuld2022quantum,
  title   = {Is quantum advantage the right goal for quantum machine learning?},
  author  = {Schuld, Maria and Killoran, Nathan},
  journal = {PRX Quantum},
  volume  = {3},
  pages   = {030101},
  year    = {2022},
  doi     = {10.1103/PRXQuantum.3.030101},
  eprint  = {2203.01340},
  archivePrefix = {arXiv}
}
@article{gentinetta2024complexity,
  title   = {The complexity of quantum support vector machines},
  author  = {Gentinetta, Gian and Thomsen, Arne and Sutter, David and Woerner, Stefan},
  journal = {Quantum},
  volume  = {8},
  pages   = {1225},
  year    = {2024},
  doi     = {10.22331/q-2024-01-11-1225},
  eprint  = {2203.00031},
  archivePrefix = {arXiv}
}
@article{hubregtsen2022training,
  title   = {Training quantum embedding kernels on near-term quantum computers},
  author  = {Hubregtsen, Thomas and Wierichs, David and Gil-Fuster, Elies and Derks, Peter-Jan H. S. and Faehrmann, Paul K. and Meyer, Johannes Jakob},
  journal = {Physical Review A},
  volume  = {106},
  pages   = {042431},
  year    = {2022},
  doi     = {10.1103/PhysRevA.106.042431},
  eprint  = {2105.02276},
  archivePrefix = {arXiv},
  note    = {Author list from memory; verify}
}
@article{nadeau2003inference,
  title   = {Inference for the generalization error},
  author  = {Nadeau, Claude and Bengio, Yoshua},
  journal = {Machine Learning},
  volume  = {52},
  number  = {3},
  pages   = {239--281},
  year    = {2003},
  doi     = {10.1023/A:1024068626366}
}
@inproceedings{nadeau1999inference,
  title     = {Inference for the generalization error},
  author    = {Nadeau, Claude and Bengio, Yoshua},
  booktitle = {Advances in Neural Information Processing Systems 12 (NIPS 1999)},
  pages     = {307--313},
  year      = {2000},
  note      = {Page range from memory; verify}
}
@inproceedings{bouckaert2004evaluating,
  title     = {Evaluating the replicability of significance tests for comparing learning algorithms},
  author    = {Bouckaert, Remco R. and Frank, Eibe},
  booktitle = {Advances in Knowledge Discovery and Data Mining (PAKDD 2004)},
  series    = {Lecture Notes in Computer Science},
  volume    = {3056},
  pages     = {3--12},
  publisher = {Springer},
  year      = {2004},
  doi       = {10.1007/978-3-540-24775-3_3}
}
@inproceedings{bouckaert2004estimating,
  title     = {Estimating replicability of classifier learning experiments},
  author    = {Bouckaert, Remco R.},
  booktitle = {Proceedings of the 21st International Conference on Machine Learning (ICML)},
  year      = {2004}
}
@article{bengio2004no,
  title   = {No unbiased estimator of the variance of K-fold cross-validation},
  author  = {Bengio, Yoshua and Grandvalet, Yves},
  journal = {Journal of Machine Learning Research},
  volume  = {5},
  pages   = {1089--1105},
  year    = {2004}
}
@article{benavoli2017time,
  title   = {Time for a change: a tutorial for comparing multiple classifiers through {B}ayesian analysis},
  author  = {Benavoli, Alessio and Corani, Giorgio and Dem{\v{s}}ar, Janez and Zaffalon, Marco},
  journal = {Journal of Machine Learning Research},
  volume  = {18},
  number  = {77},
  pages   = {1--36},
  year    = {2017}
}
@article{benavoli2016should,
  title   = {Should we really use post-hoc tests based on mean-ranks?},
  author  = {Benavoli, Alessio and Corani, Giorgio and Mangili, Francesca},
  journal = {Journal of Machine Learning Research},
  volume  = {17},
  number  = {5},
  pages   = {1--10},
  year    = {2016}
}
@misc{baycomp,
  title   = {baycomp: Bayesian comparison of classifiers (Python library)},
  author  = {Dem{\v{s}}ar, Janez and Benavoli, Alessio and Corani, Giorgio},
  howpublished = {\url{https://github.com/janezd/baycomp}; docs: \url{https://baycomp.readthedocs.io}},
  note    = {Accessed 2026-12-01; authorship from memory, verify}
}
@article{demsar2006statistical,
  title   = {Statistical comparisons of classifiers over multiple data sets},
  author  = {Dem{\v{s}}ar, Janez},
  journal = {Journal of Machine Learning Research},
  volume  = {7},
  pages   = {1--30},
  year    = {2006}
}
@article{dietterich1998approximate,
  title   = {Approximate statistical tests for comparing supervised classification learning algorithms},
  author  = {Dietterich, Thomas G.},
  journal = {Neural Computation},
  volume  = {10},
  number  = {7},
  pages   = {1895--1923},
  year    = {1998},
  doi     = {10.1162/089976698300017197}
}
@article{delong1988comparing,
  title   = {Comparing the areas under two or more correlated receiver operating characteristic curves: a nonparametric approach},
  author  = {DeLong, Elizabeth R. and DeLong, David M. and Clarke-Pearson, Daniel L.},
  journal = {Biometrics},
  volume  = {44},
  number  = {3},
  pages   = {837--845},
  year    = {1988},
  doi     = {10.2307/2531595}
}
@article{ojala2010permutation,
  title   = {Permutation tests for studying classifier performance},
  author  = {Ojala, Markus and Garriga, Gemma C.},
  journal = {Journal of Machine Learning Research},
  volume  = {11},
  pages   = {1833--1863},
  year    = {2010}
}
@article{phipson2010permutation,
  title   = {Permutation p-values should never be zero: calculating exact p-values when permutations are randomly drawn},
  author  = {Phipson, Belinda and Smyth, Gordon K.},
  journal = {Statistical Applications in Genetics and Molecular Biology},
  volume  = {9},
  number  = {1},
  pages   = {Article 39},
  year    = {2010},
  doi     = {10.2202/1544-6115.1585},
  eprint  = {1603.05766},
  archivePrefix = {arXiv}
}
@article{varoquaux2018cross,
  title   = {Cross-validation failure: small sample sizes lead to large error bars},
  author  = {Varoquaux, Ga{\"e}l},
  journal = {NeuroImage},
  volume  = {180},
  pages   = {68--77},
  year    = {2018},
  doi     = {10.1016/j.neuroimage.2017.06.061},
  eprint  = {1706.07581},
  archivePrefix = {arXiv},
  note    = {Journal volume/pages/DOI from memory; verify}
}
@article{bates2024cross,
  title   = {Cross-validation: what does it estimate and how well does it do it?},
  author  = {Bates, Stephen and Hastie, Trevor and Tibshirani, Robert},
  journal = {Journal of the American Statistical Association},
  year    = {2024},
  doi     = {10.1080/01621459.2023.2197686},
  eprint  = {2104.00673},
  archivePrefix = {arXiv}
}
@article{combrisson2015exceeding,
  title   = {Exceeding chance level by chance: The caveat of theoretical chance levels in brain signal classification and statistical assessment of decoding accuracy},
  author  = {Combrisson, Etienne and Jerbi, Karim},
  journal = {Journal of Neuroscience Methods},
  volume  = {250},
  pages   = {126--136},
  year    = {2015},
  doi     = {10.1016/j.jneumeth.2015.01.010},
  note    = {DOI from memory; verify}
}
@article{saeb2017need,
  title   = {The need to approximate the use-case in clinical machine learning},
  author  = {Saeb, Sohrab and Lonini, Luca and Jayaraman, Arun and Mohr, David C. and Kording, Konrad P.},
  journal = {GigaScience},
  volume  = {6},
  number  = {5},
  year    = {2017},
  doi     = {10.1093/gigascience/gix019},
  note    = {Full text not accessed; author list from memory; verify}
}
@article{little2017using,
  title   = {Using and understanding cross-validation strategies. Perspectives on Saeb et al.},
  author  = {Little, Max A. and Varoquaux, Ga{\"e}l and Saeb, Sohrab and Lonini, Luca and Jayaraman, Arun and Mohr, David C. and Kording, Konrad P.},
  journal = {GigaScience},
  volume  = {6},
  number  = {5},
  year    = {2017},
  doi     = {10.1093/gigascience/gix020}
}
@article{field2007bootstrapping,
  title   = {Bootstrapping clustered data},
  author  = {Field, Christopher A. and Welsh, Alan H.},
  journal = {Journal of the Royal Statistical Society: Series B (Statistical Methodology)},
  volume  = {69},
  number  = {3},
  pages   = {369--390},
  year    = {2007},
  doi     = {10.1111/j.1467-9868.2007.00593.x}
}
@article{holm1979simple,
  title   = {A simple sequentially rejective multiple test procedure},
  author  = {Holm, Sture},
  journal = {Scandinavian Journal of Statistics},
  volume  = {6},
  number  = {2},
  pages   = {65--70},
  year    = {1979}
}
@article{benjamini1995controlling,
  title   = {Controlling the false discovery rate: a practical and powerful approach to multiple testing},
  author  = {Benjamini, Yoav and Hochberg, Yosef},
  journal = {Journal of the Royal Statistical Society: Series B (Methodological)},
  volume  = {57},
  number  = {1},
  pages   = {289--300},
  year    = {1995},
  doi     = {10.1111/j.2517-6161.1995.tb02031.x}
}
```
