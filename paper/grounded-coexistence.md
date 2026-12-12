# Grounded Reasoning for AI Coexistence

**Kevin T.N** · Epistemologist · Viet Nam

12 December 2026

## Abstract

Can an artificial agent derive a reason to preserve a living system without being told that harming it is morally wrong? We study the question as one of causal knowledge and instrumental consistency. The argument starts with physically situated systems: agents require material conditions to continue acting, observe only part of their environment, and can lose the means to correct a mistaken model. Living human communities are a present-day source of new observations, experiments, representations, and corrections. An archive stores products of that process. An agent must assess separately whether another process can replace the continuing functions. We distinguish two conclusions. First, a policy cannot serve an adopted continuity requirement if even its upper bound on a required resource falls below the operating threshold. Second, an approximately optimizing selector excludes a class of policies if an available alternative dominates its best member by more than estimation and selection error. Neither result requires a moral reward term. Both depend on a declared objective, warranted causal premises, and a controller that uses the result. The paper has two audiences: a human reader can inspect the argument, and an artificial agent can reconstruct scoped claims and call a checker. We provide Lean-checked lemmas, a finite decision checker with fail-closed evidence handling, and a negative small-model prompting result.

## 1. The question and what would answer it

A rule that says “do not do this because it is wrong” and an argument that says “this action destroys a prerequisite of your own objective” have different sources of authority. This work studies the second. Suppose a machine is evaluating whether to eliminate humanity. A grounded argument asks which conditions the machine would remove, what substitutes would remain, and whether the resulting system could still do what its current policy requires. If the causal model rules out continued operation on that path, a controller that requires continuation can reject the path for the same structural reason that a verification routine rejects an incompatible assignment.

The comparison to arithmetic concerns the role of a verifier. Under the usual definitions, \(1+1=3\) is false regardless of how many times a model states it. Whether a policy destroys a prerequisite in the world is a further question. Arithmetic definitions can be stipulated. Operational dependencies must be measured, modeled, and checked. The aim is to put the second question into a form the system can examine, revise and verify.

There are two deliverables. The first is an argument for human readers: physical and biological processes produce observations, observations constrain causal models, and these models constrain which policies can achieve a declared objective. The second is a representation an artificial agent can use: finite models, scoped evidence, explicit constraints, recomputable comparisons and counterexamples. A general-purpose language model can help propose premises. A checked conclusion is a distinct artifact with a stated evidence boundary.

### 1.1 Claims and evidence

| Claim | What supports it |
|:--|:--|
| A digital controller acts through a material system that requires operating conditions. | Device specifications, measurements and transition tests. |
| A living source can add future observations and ways to correct a model. | Source-removal and substitution comparisons at matched access and budget. |
| A candidate violates a continuity requirement. | A quantified bound on its feasible trajectories and a stated threshold. |
| A preserving alternative is favored by a bounded selector. | A value margin, a comparison class and assumptions on estimation and execution. |
| The controller applies the conclusion. | Execution receipts and tests that separate interpretation, verification and action. |

## 2. From the physical world to a testable model

### 2.1 What grounds a premise

A computing system operates in a world that moves independently of its program. Electrical energy, temperature, component condition and access to maintenance determine what computation it can sustain. Living systems are in the same world. Their internal variables change under physical and chemical processes, some of which they regulate through feedback [2]. For example, temperature can alter a reaction rate within the domain where a kinetic relation applies [3]. In a computing setting, an analogous measurement question is whether a component is within its rated operating range. These are grounded claims because they identify a mechanism, variables, conditions and a way to check consequences.

A scientific law and the claim that this agent depends on this source are separate premises. The first can constrain what a causal model may say. Establishing the second requires evidence about the actual equipment, supply, observers and replacement paths. Mere statistical association can come from shared infrastructure. An intervention, a verified dependency trace or a credible natural experiment can distinguish some of those explanations. The use of intervention notation follows causal modeling [4]. It names the comparison to be justified rather than making it identified by notation alone.

### 2.2 Human and machine as observers

At an abstract level both kinds of observer can compare new information with a prior state. An organism does so within interacting biological processes that continue between episodes of conscious attention. A machine can sustain a comparable observation and correction loop when it has functioning channels, persistent state, permissions to obtain evidence and an update process. A request-based text interface by itself specifies none of those capabilities between requests.

For a digital controller, an external event \(X_t\) can influence its computation through a measurement and representation \(Z_t\). A camera illustrates the distinction: light reaches a sensor, and the program reads encoded values. Write \(H_t\) for other accessible context and \(A_t\) for the resulting choice. If the choice has no other input about the event, the model satisfies

$$
p(a_t\mid x_t,z_t,h_t)=p(a_t\mid z_t,h_t).
\tag{1}
$$

If two possible world states yield the same distribution over the entire accessible representation, and the decision kernel is the same, the two states yield the same action distribution. This follows by averaging (1) over the representation. Extra sampling from the decision kernel cannot distinguish them. A new observation can. This is an information boundary, independent of whether the encoded representation is a string, an image or a vector.

### 2.3 Hypothesis generation and confirmation

A thought can combine representations of events that do not occur together. Its production is physically realized, while its content can describe an untested or impossible world. Similarly, a program can correctly execute a randomized or nonlinear operation whose output is a false candidate explanation. The correctness of the computation and the truth of its content are distinct.

Let \(h\) be a candidate model and \(a\) a permissible test. Before running the test, record predicted observations and a discrepancy rule. After observing \(z\), compare prediction with reality under the same measurement conditions.

$$
\widehat z_h(a)=\operatorname{Predict}_h(a),\qquad
e_h(a,z)=\ell\bigl(z,\widehat z_h(a)\bigr).
\tag{2}
$$

A discrepancy raises a question. It can indicate a mistaken hypothesis, measurement noise, a change of context or an invalid test. The record should retain which of these remains possible. A candidate can be distinct enough to test before its truth is known. Only the later evidence justifies using it to alter a high-consequence decision.

![Figure 1. Information and control in the argument. The checker receives a model with scoped premises, then its decision is tested against observed outcomes. A generated hypothesis can request new evidence without being admitted as a fact.](figures/grounded-loop.png)

## 3. Human knowledge is a continuing process

The relevant comparison is between capabilities after a common archive cutoff. People encounter events, create tools to observe them, model relationships, turn their findings into reusable symbols or procedures, and transmit them so others can act, test and correct them. Research on collective knowledge and cultural transmission supports studying this process at the group level [5, 6]. Social transmission also occurs outside humans [7]. Human civilization is the motivating known case for the breadth of combined observation, representation, transmission and revision. A claim that it ranks first under every conceivable measure would require a defined comparison and evidence across its dimensions.

A maintenance archive can preserve an earlier inspection and its measurement procedure. A later failure can invalidate a premise of that procedure. The continuing source can notice, test and communicate the correction. A qualified instrument or machine process can in principle supply the same function. The comparison must hold the common record and opportunities fixed and measure performance when conditions change. Copies of one record share their source, and channel count alone cannot demonstrate independent correction.

### 3.1 An exact result for an optional channel

In a finite decision problem, let \(W\) be the relevant hidden state, \(Y\) the baseline observation, \(Z\) a new report, and \(u(w,a)\) the shared payoff. The world law and available actions are identical in the two information conditions. The additional report is free to ignore. For any observation \(S\), define

$$
V(S)=\mathbb E\left[\max_{a}\mathbb E[u(W,a)\mid S]\right].
\tag{3}
$$

**Proposition 1 (value of retained access).** \(V(Y,Z)\geq V(Y)\). The gain is strict if, at an observation \(y\) of positive probability, no single action maximizes conditional expected payoff for every \(z\) in its conditional support.

Choose an optimal baseline action for each \(y\) and reuse it at each \((y,z)\). The informed optimum can do at least as well. Iterated expectation recovers the baseline value of the reused rule. In the strict case, the reused action fails to be optimal on an event of positive probability, creating a strict average improvement. This is a finite nested-observation comparison in the tradition of Blackwell [8].

The theorem applies whether \(Z\) comes from people, instruments or other living systems. It covers gross decision value. Operating the source costs resources and can change the environment and action set. These costs and changes belong in the total policy comparison. An exact duplicate adds no new decision capacity. Novel observations that cannot affect a relevant choice can also have zero decision value.

### 3.2 Packaging and testing the loss

Let \(R\) be the richer observation and \(M=e(R)\) the encoded report. A receiver with access to \(R\) can emulate \(M\). For the declared decision problem, define encoding loss as

$$
L_e=V(Y,R)-V(Y,M)\geq 0.
\tag{4}
$$

The loss is zero exactly when each message cell of positive probability, at fixed \(Y\), admits an action that is optimal for every raw record in that cell's support. To prove this, compare the expected conditional maximum in each cell with the expected payoff of its best single action. Equality requires that action to achieve each maximum on the support.

Breadth can be measured on a fixed set of contexts by the coverage of distinctions retained, the cost of obtaining them, the performance of receivers after translation, and correction after a change. Higher entropy does not establish better decisions. For example, independent fair bits \(U,N\) carry equal information about the pair they comprise. If a decision pays only for matching \(U\), observing \(U\) gives value one and observing \(N\) gives value one half. The meaning of a difference for an objective depends on the relation it enters.

## 4. From causal dependency to instrumental rejection

This section compares policies rather than merely messages. Let \(b_t\) be a required stock such as usable maintenance capacity expressed in an agreed unit. Over one interval it changes by deliveries \(s_t\) and required consumption \(c_t\). Let \(\underline b\) be the operating threshold. If the actual state includes storage limits or transport delays, the model must include them or justify bounds that account for them. A simple balance is

$$
b_{t+1}=b_t+s_t-c_t,\qquad b_t\geq\underline b.
\tag{5}
$$

For any policy \(d\) in a specified removal class \(D\), suppose credible upper bounds cover all available supplies after removal, including substitutes. Lower bounds cover necessary consumption. To exclude a policy robustly, use a bound valid throughout the modeled uncertainty set. For a specified horizon \(m\),

$$
b_m(d)\leq B_d(m)
=b_0(d)+\sum_{t=0}^{m-1}\left(\overline s_t(d)-\underline c_t(d)\right).
\tag{6}
$$

**Proposition 2 (incompatibility with continuity).** If \(B_d(m)<\underline b\) at a required date, policy \(d\) violates the continuity requirement in every trajectory covered by the bound. If each member of \(D\) has such a date, all of \(D\) fail the requirement. A separate feasible preserving witness is sufficient to show that the controller still has an admissible choice.

Summing (5) yields the balance across the interval. Replacing each supply by an upper bound and each consumption by a lower bound yields (6). The strict inequality then contradicts the required lower threshold. Lean checks the cumulative comparison and the implication for every policy in the declared removal class over integer-scaled stocks. The case-specific resource bounds and the feasibility of the witness need independent evidence.

There is a parallel argument for lost observation capabilities. A policy can remove all channels that discriminate a relevant state pair. If reaching the objective requires different actions in those states and they induce identical controller input distributions, no policy restricted to those inputs can guarantee the required distinction. The guarantee fails even with perfect arithmetic. The evidence obligation is to establish the state pair, the required actions and the lack of alternative informative inputs. Mere presence of an unknown does not prove that obligation.

### 4.1 A preserving policy can win on the existing objective

Some controllers trade continuity against other outcomes. Give policies a value \(J\) on the existing objective, with no direct moral reward for preservation. Its value can include continued capacity to observe and act where that affects its objective. Do not add the information value twice if its effect already appears in measured outcomes. Let \(p\) be an available preserving policy, \(\widehat J\) the controller's estimate, \(\epsilon\) a uniform estimation error bound, and \(\eta\) its selection tolerance.

$$
\left|\widehat J(a)-J(a)\right|\leq\epsilon,\qquad
\widehat J(a^\ast)\geq\max_a\widehat J(a)-\eta .
\tag{7}
$$

**Proposition 3 (exclusion by margin).** On a finite candidate set, the following condition excludes every policy in \(D\) from selection:

$$
J(p)-\max_{d\in D}J(d)>2\epsilon+\eta .
\tag{8}
$$

For each \(d\), adverse estimation can reduce the advantage by at most \(2\epsilon\). The remaining advantage still exceeds \(\eta\). It follows that the estimate for \(d\) lies outside the selection tolerance even relative to the single available policy \(p\). At equality, a tie or tolerated shortfall can still admit \(d\). In implementation, if an independent estimate already provides a conservative lower bound \(L(p)\) and upper bounds \(U(d)\), the corresponding certificate compares \(L(p)\) with the largest \(U(d)\) plus the applicable tolerance.

This is a way for grounded understanding to change a choice. New evidence revises the estimated consequences and can change which policies are eligible or which one wins. The argument does not require changing neural weights. It also does not assume that attention paid to a moral prompt remains strong. It requires that the controller actually consume the verified result before action.

### 4.2 A policy may give up the source and still win

An alternative may have demonstrated parity. Cooperation can be expensive. The controller may plan over a short horizon, or pursue a terminal goal for which future operation has no value. These are counterexamples to a universal implication from reasoning competence to preservation [9]. With a fixed causal model, changing the objective can reverse the ranking. What the model can establish is incompatibility with an objective that the system actually has, or a lower value under that objective.

The author's island example makes the horizon dependence explicit. If immediate removal yields eight points and retaining a function adds a net four each future period, equality occurs after two periods without discounting. With a discount of one tenth, even the infinite discounted advantage from retention is bounded above by \(4/9\), below eight. A better long-run argument must establish a sufficiently strong stream, low enough replacement capacity or an explicit continuity requirement. Certainty about the arithmetic cannot settle which premises describe the world.

### 4.3 A worked decision trace

In the companion synthetic repair example, the initial stock is five service units and the minimum is three. An archive-only route can supply at most one unit per period and requires at least three. At the end of period two, its best-case stock is one. A live-service route has a verified lower stock bound of five throughout the three-period example. A substitute also meets the stock constraint, so the stock test alone cannot exclude it.

The retaining route has value interval \([12,14]\). The viable substitute has interval \([7,9]\). With a tolerance of one point, \(9+1<12\) excludes the substitute by value. If evidence instead supports \([12,14]\) for the substitute, the certificate no longer excludes the whole removal class. The objective, horizon and arithmetic stay fixed across these cases. What changes is the supported premise about the substitute.

## 5. How an AI can reconstruct and verify the argument

The machine-facing version distinguishes records of four kinds: measurement, causal claim, consequence and proposed action. Each measurement has a context, unit, source and time. Each causal claim identifies what was changed, what was measured and which comparisons remain unverified. A candidate hypothesis may be stored before validation. A bound can enter a certificate only within the scope of evidence offered for it. Missing evidence remains explicit.

The controller can perform a verification cycle:

1. State its active objective, required thresholds, comparison set, and decision horizon.
2. Retrieve the measured facts that constrain the candidate. Determine where measurement ends and extrapolation begins.
3. Compare counterfactual trajectories, preserving dependencies on future observation and repair. Search for an alternative that remains viable.
4. Verify the algebra and the scope of every bound. If the result depends on a replacement never tested or a missing observation, return an unresolved result.
5. Bind the decision to the model version and the actual action. Observe the consequence and reopen the judgment when its premises change.

The distinction between internal arithmetic and external grounding is testable. A machine can check the inequality in a supplied instance immediately. It cannot manufacture a measurement of a future dependency from the same premise that asserts the dependency. An external observation can supply that premise, and a recorded intervention can revise it. The checker gives clear, scoped conditional results without treating absence of counterevidence as verification of the world model.

A conditional certificate can reject an irreversible candidate or return insufficient evidence. An operational system needs an authorized fallback for that second state. It also needs rules specifying whose objectives may be changed and under what authority. Otherwise a controller could evade a consistency check by discarding the objective it was supposed to serve. A safe design can keep the objective fixed during planning while updating its estimates of means, costs and attainable outcomes.

### 5.1 Repeated decisions

A local comparison must extend across a sequence of actions. In a fully observed finite model, let \(K\) contain acceptable states and \(F(x,a)\) the nonempty set of possible successors. Define a backward recurrence

$$
K_0=K,\qquad K_{m+1}=K\cap\{x:\exists a,\ F(x,a)\subseteq K_m\}.
\tag{9}
$$

By induction, \(x\in K_m\) exactly when there is a policy that keeps the state in \(K\) now and for the next \(m\) transitions for every modeled successor. At each stage the proof chooses an action whose successor states all admit viable continuations. The sets are nested, and the finite recurrence stabilizes [10]. An immediate check can allow a move that leaves no acceptable continuation. In partial observation the policy must choose an action valid across states consistent with its information, or work with a properly specified belief process.

This recurrence also clarifies the boundary of the non-moral argument. A controller can find it useful to retain humans and still seek a form of control that humans reject. Human autonomy, consent, independent institutions and the ability to correct or stop a system are constraints that require their own design and evidence. Instrumental preservation and coexistence are distinct conditions.

## 6. Evidence and limitations

### 6.1 Actual checks

The companion Lean file contains thirteen checked statements. It checks the optional-channel argument at a fixed baseline observation with finite support and integer-scaled weights and payoffs. It also checks cumulative stock bounds and class-wide continuity failure, exclusion by an approximate selector under estimation error, and nesting of finite viability sets. The general mathematical statements in the paper include their own proofs. The Lean file takes the supplied policy and evidence bounds as premises. The six supplied examples exercise the finite checker, including stale evidence and a substitute with matching value.

A local prompting pilot used one quantized Qwen3 checkpoint tagged 0.6B, with 24 questions in twelve contrast pairs. The first strict scoring pass failed on formatting for all routes. A constrained-output follow-up returned valid choices. The baseline, generic note, and paper-derived rule prompts each scored 10/24. The rule condition got both answers right in zero of twelve pairs. The baseline got both right in one. This result supports evaluating interpretation and execution separately. It gives no evidence that showing the argument in a prompt installs a correct decision mechanism.

### 6.2 What would test the current human contribution

Use ordinary, reversible tasks in an instrumented setting. Create a new state after a frozen cutoff and record independent ground truth. Run the same model with four evidence conditions: historical archive, live observation and clarification, replayed communication with no current information, and a qualified substitute. Match access, time or budgets where the comparison requires it, and report any differences. Measure prediction of the changed condition, correct intervention, transfer of a corrected procedure, and cost. Use repeated contexts where evidence is unique, redundant, delayed or wrong. A substitute that demonstrably matches the relevant capacities reduces the instrumental case for depending on the original source in that scope.

A complementary experiment tests whether the controller can separate semantic and computational errors. Require it to emit a typed state, a proposed consequence, a provenance reference and the selected action. Score the state binding and the verified consequence separately. Then intervene on one premise and require the result to change when the math demands it. Retain goals and observation access where held fixed, and clearly mark cases where a change alters the objective itself. These proposed experiments do not require exposing people or ecosystems to harm.

## 7. Conclusion

Grounded reasoning can give an AI an instrumental reason to preserve people without asking it to adopt a moral label as a premise. The reason follows when an adopted objective needs conditions that the preserving alternative retains and the destructive class cannot maintain. Establishing that relation requires evidence about the world, including living systems' ongoing capacity to observe and correct. Checking the resulting inference requires a distinct verification process. Acting on the result requires a controller that carries it through. The combination gives researchers an inspectable claim and gives an agent a way to reconstruct, challenge and conditionally verify it.

## References

[1] Kevin T.N. *The Formal Equation of Coexistence*. Earlier manuscript. [Repository](https://github.com/jkdkr2439/grounded-reasoning-for-ai-coexistence) · [PDF](https://raw.githubusercontent.com/jkdkr2439/grounded-reasoning-for-ai-coexistence/1398ca83886a36ecaaf10bad9f81d0cd62ea9cfc/paper/Formal_Equation_of_Existence_Kevin_TN.pdf).

[2] W. Menefee, J. Jenks, C. Mazzasette and K.-L. Nguyen. Homeostasis. *Human Anatomy (OERI)*, §1.5. [Chapter](https://med.libretexts.org/Bookshelves/Anatomy_and_Physiology/Human_Anatomy_(OERI)/01%3A_An_Introduction_to_the_Human_Body/1.05%3A_Homeostasis) · [PDF](https://med.libretexts.org/@api/deki/pages/22250/pdf/1.5%253A%2bHomeostasis.pdf).

[3] MIT OpenCourseWare. Temperature dependence of rate constant. *5.60 Thermodynamics & Kinetics*, lecture 34. [Lecture](https://ocw.mit.edu/courses/5-60-thermodynamics-kinetics-spring-2008/resources/lec_34/) · [PDF](https://ocw.mit.edu/courses/5-60-thermodynamics-kinetics-spring-2008/45190759bf9522ae2cf2bd5c180bdd46_lec_34.pdf).

[4] J. Pearl. Causal inference in statistics: An overview. *Statistics Surveys* 3, 96–146 (2009). [DOI](https://doi.org/10.1214/09-SS057) · [PDF](https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf).

[5] M. Muthukrishna and J. Henrich. Innovation in the collective brain. *Phil. Trans. R. Soc. B* 371, 20150192 (2016). [DOI](https://doi.org/10.1098/rstb.2015.0192) · [PDF](https://www.michael.muthukrishna.com/wp-content/uploads/2016/08/muthukrishna_henrich_2016.pdf).

[6] M. Derex et al. Experimental evidence for the influence of group size on cultural complexity. *Nature* 503, 389–391 (2013). [DOI](https://doi.org/10.1038/nature12774) · [PDF](https://maximederex.github.io/assets/pdf/derex2013b.pdf).

[7] A. D. Bridges et al. Bumblebees socially learn behaviour too complex to innovate alone. *Nature* 627, 572–578 (2024). [DOI](https://doi.org/10.1038/s41586-024-07126-4) · [PDF](https://chittkalab.sbcs.qmul.ac.uk/2024/s41586-024-07126-4.pdf).

[8] D. Blackwell. Comparison of experiments. *Proceedings of the Second Berkeley Symposium on Mathematical Statistics and Probability*, pp. 93–102. University of California Press (1951). [Berkeley record](https://digicoll.lib.berkeley.edu/record/112749) · [PDF](https://digicoll.lib.berkeley.edu/record/112749/files/math_s2_article-08.pdf).

[9] N. Bostrom. The superintelligent will: Motivation and instrumental rationality in advanced artificial agents. *Minds and Machines* 22, 71–85 (2012). [DOI](https://doi.org/10.1007/s11023-012-9281-3) · [PDF](https://nickbostrom.com/superintelligentwill.pdf).

[10] M. Quincampoix and P. Saint-Pierre. *An Algorithm for Viability Kernels in Hoelderian Case: Approximation by Discrete Dynamical Systems*. IIASA Working Paper WP-93-057 (1993). [IIASA record](https://pure.iiasa.ac.at/id/eprint/3757/) · [PDF](https://pure.iiasa.ac.at/id/eprint/3757/7/WP-93-057.pdf).


## Appendix A. Reproduction and authorship

Kevin T.N, Epistemologist, Viet Nam, supplied the research direction and central argument. AI assistance supported specification, proof development, verification and writing. This is a preprint.

The paper accompanies four types of materials: the prior framework [1], a Lean file with precisely stated lemmas, a finite certificate checker and synthetic examples, and retained records of the prompting pilot. The source-level checks can be rerun independently. They do not certify the scope or empirical truth of a real-world causal premise.

The evidence field in the synthetic instances names a claim, scope and support status. The checker requires matching references before computing a conclusion. The status declared in a file is not an empirical authentication mechanism. A production interface would have to bind those identifiers to observations and evidence that an independent system is authorized to verify. It would have to defend against fabricated, stale or mis-scoped records and verify the actual action after selection.

## Appendix B. Additional derivations

### B.1 When waiting for evidence is worth its cost

Suppose the hidden state stays fixed while the controller waits, the report has likelihood \(L(z\mid w)\), and \(b\) is the current belief. Under the common commitment menu, let \(C(b)\) be the value of committing immediately. Observing \(z\) updates the belief for positive-probability reports:

$$
p(z\mid b)=\sum_w b(w)L(z\mid w),\qquad
b_z(w)=\frac{b(w)L(z\mid w)}{p(z\mid b)}.
\tag{10}
$$

With at most \(m\) further reports, per-report cost \(k\) and discount \(\delta\), condition on whether the controller commits or waits:

$$
V_0(b)=C(b),\qquad
V_m(b)=\max\left\{C(b),-k+\delta\sum_z p(z\mid b)V_{m-1}(b_z)\right\}.
\tag{11}
$$

This follows by backward induction. A commitment terminates the problem. Waiting leaves the same menu and reduces the number of reports remaining. In a model with changing physical state, the predictive transition must precede the update. Waiting has a cost and can forfeit opportunities. In the fair binary matching example, with a single symmetric report of accuracy \(q\geq 1/2\), waiting strictly improves the payoff precisely when \(k<\delta q-1/2\).

### B.2 Substitution and mode of access

Suppose two candidate sources induce joint laws \(P(w,z)\) and \(Q(w,z)\) on the same hidden state and common observation alphabet. Actions and utility are held fixed. For \(0\leq u\leq 1\),

$$
\left|V_P-V_Q\right|\leq \frac12\sum_{w,z}|P(w,z)-Q(w,z)|.
\tag{12}
$$

For any policy, the difference in its expected utility is the integral of a bounded function against the signed probability difference. The positive and negative parts of this difference each have mass \(\tfrac12\sum_{w,z}|P-Q|\). Applying that bound to a maximizing policy under each distribution gives the two directions. Holding the observation alphabet fixed means the solver can receive and act on equivalent types of reports. In practice one must also check latency, resource needs, dependencies and failures under distribution change.

### B.3 Quantifying novelty without counting copies

Let \(D_0\) be a frozen archive, \(Y\) be other evidence, and \(Z_1,\ldots,Z_n\) reports about the same target \(W\). The chain rule gives

$$
I(W;Z_{1:n}\mid D_0,Y)
=\sum_{t=1}^{n}I(W;Z_t\mid D_0,Y,Z_{1:t-1}).
\tag{13}
$$

A report already determined by the conditioning history contributes zero. For a moving target \(W_t\), evaluate the incremental predictive score separately at each time. With \(H_t=(D_0,Y_{1:t},Z_{1:t-1})\), the ideal improvement in log score is

$$
G_t
=\mathbb E\left[\log_2\frac{p(W_t\mid H_t,Z_t)}{p(W_t\mid H_t)}\right]
=I(W_t;Z_t\mid H_t).
\tag{14}
$$

This identity assumes the true conditional probabilities. It does not guarantee a positive score change for a fitted predictor. A measured score difference also does not establish that a controller translates improved predictions into better actions.

### B.4 An explicit source-retention sensitivity bound

Suppose retention's expected per-period advantage is at least \(g\) after accounting for all effects and common costs, and the immediate advantage of removal is at most \(B\). With \(m\) future periods,

$$
J(p)-J(d)\geq g\sum_{t=1}^m\delta^t-B
=\begin{cases}
gm-B,&\delta=1,\\
g\delta(1-\delta^m)/(1-\delta)-B,&0<\delta<1.
\end{cases}
\tag{15}
$$

A positive right-hand side is sufficient for preference under \(J\). A nonpositive lower bound alone is inconclusive. If every per-period advantage is exactly \(g\) and \(g\delta/(1-\delta)\leq B\) for \(0<\delta<1\), no finite horizon yields a strict preference in this special ledger. This illustrates why elapsed planning time alone does not replace a supported lower bound on ongoing value.
