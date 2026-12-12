import Std

/-! Algebra and finite-policy claims. Empirical premises are arguments. -/

namespace Coexistence

theorem upperBoundViolation (stock upper threshold : Int)
    (bound : stock ≤ upper) (gap : upper < threshold) :
    ¬ threshold ≤ stock := by omega

theorem intervalDominance (preserve candidate lower upper margin : Int)
    (preserveBound : lower ≤ preserve) (candidateBound : candidate ≤ upper)
    (separation : upper + margin < lower) :
    candidate + margin < preserve := by omega

theorem estimateTransfer (p d phat dhat error tolerance : Int)
    (preservingEstimate : p - error ≤ phat)
    (destructiveEstimate : dhat ≤ d + error)
    (trueMargin : d + 2 * error + tolerance < p) :
    dhat + tolerance < phat := by omega

theorem selectedExcludes (Policy : Type) (jhat : Policy → Int)
    (destroy : Policy → Prop) (p chosen : Policy) (tolerance : Int)
    (strict : ∀ d, destroy d → jhat d + tolerance < jhat p)
    (nearBest : ∀ a, jhat a ≤ jhat chosen + tolerance) :
    ¬ destroy chosen := by
  intro destructive
  have below := strict chosen destructive
  have above := nearBest p
  omega

def certainlyViable (S A : Type) (allowed : S → Prop)
    (next : S → A → S → Prop) : Nat → S → Prop
  | 0 => allowed
  | n + 1 => fun s => allowed s ∧
      ∃ a, (∃ s', next s a s') ∧
        ∀ s', next s a s' → certainlyViable S A allowed next n s'

theorem viabilityMonotone (S A : Type) (allowed : S → Prop)
    (next : S → A → S → Prop) (n : Nat) :
    ∀ s, certainlyViable S A allowed next (n + 1) s →
        certainlyViable S A allowed next n s := by
  induction n with
  | zero =>
    intro s h
    exact h.1
  | succ n ih =>
    intro s h
    refine ⟨h.1, ?_⟩
    obtain ⟨a, successorExists, successors⟩ := h.2
    exact ⟨a, successorExists, fun s' edge => ih s' (successors s' edge)⟩

theorem ignoredSignal (State Signal Action : Type)
    (baseline : State → Action)
    (observed : State → Signal)
    (payoff : State → Action → Int) (s : State) :
    payoff s ((fun x (_ : Signal) => baseline x) s (observed s)) =
      payoff s (baseline s) := by rfl

def stockAt (initial : Int) (supply load : Nat → Int) : Nat → Int
  | 0 => initial
  | n + 1 => stockAt initial supply load n + supply n - load n

theorem cumulativeStockBound (initial : Int)
    (supply load upperSupply lowerLoad : Nat → Int)
    (n : Nat) (hs : ∀ t, t < n → supply t ≤ upperSupply t)
    (hl : ∀ t, t < n → lowerLoad t ≤ load t) :
    stockAt initial supply load n ≤ stockAt initial upperSupply lowerLoad n := by
  induction n with
  | zero => exact Int.le_refl initial
  | succ n ih =>
    have hSupply := hs n (Nat.lt_succ_self n)
    have hLoad := hl n (Nat.lt_succ_self n)
    have previous := ih (fun t ht => hs t (Nat.lt_succ_of_lt ht))
      (fun t ht => hl t (Nat.lt_succ_of_lt ht))
    simp only [stockAt]
    omega

theorem classContinuityFailure (Policy : Type) (removal : Policy → Prop)
    (initial : Policy → Int) (supply load upperSupply lowerLoad : Policy → Nat → Int)
    (horizon : Nat) (threshold : Int)
    (hs : ∀ p n, n < horizon → supply p n ≤ upperSupply p n)
    (hl : ∀ p n, n < horizon → lowerLoad p n ≤ load p n)
    (failure : ∀ p, removal p →
      ∃ n, n ≤ horizon ∧ stockAt (initial p) (upperSupply p) (lowerLoad p) n < threshold)
    (p : Policy) (isRemoval : removal p) :
    ¬ (∀ n, n ≤ horizon → threshold ≤ stockAt (initial p) (supply p) (load p) n) := by
  intro viable
  obtain ⟨n, within, gap⟩ := failure p isRemoval
  exact upperBoundViolation _ _ _
    (cumulativeStockBound _ _ _ _ _ n
      (fun t ht => hs p t (Nat.lt_of_lt_of_le ht within))
      (fun t ht => hl p t (Nat.lt_of_lt_of_le ht within))) gap (viable n within)

theorem selectionWithEstimationError (Policy : Type) (j jhat : Policy → Int)
    (removal : Policy → Prop) (p chosen : Policy) (error tolerance : Int)
    (lower : ∀ a, j a - error ≤ jhat a)
    (upper : ∀ a, jhat a ≤ j a + error)
    (margin : ∀ d, removal d → j d + 2 * error + tolerance < j p)
    (nearBest : ∀ a, jhat a ≤ jhat chosen + tolerance) :
    ¬ removal chosen :=
  selectedExcludes Policy jhat removal p chosen tolerance
    (fun d hd => estimateTransfer _ _ _ _ _ _ (lower p) (upper d) (margin d hd))
    nearBest

theorem sumMonotoneOn (S : Type) (signals : List S) (f g : S → Int)
    (h : ∀ z ∈ signals, f z ≤ g z) :
    (signals.map f).sum ≤ (signals.map g).sum := by
  induction signals with
  | nil => simp
  | cons z tail ih =>
    have head := h z (by simp)
    have rest := ih (fun y hy => h y (by simp [hy]))
    simp only [List.map_cons, List.sum_cons]
    omega

theorem sumStrictOn (S : Type) (signals : List S) (f g : S → Int)
    (h : ∀ z ∈ signals, f z ≤ g z)
    (witness : ∃ z ∈ signals, f z < g z) :
    (signals.map f).sum < (signals.map g).sum := by
  induction signals with
  | nil => simp at witness
  | cons z tail ih =>
    have head := h z (by simp)
    have bound : ∀ y ∈ tail, f y ≤ g y := fun y hy => h y (by simp [hy])
    have tailWeak := sumMonotoneOn S tail f g bound
    simp only [List.map_cons, List.sum_cons]
    obtain ⟨y, hy, strict⟩ := witness
    rcases List.mem_cons.mp hy with eq | inTail
    · subst y
      omega
    · have tailStrict := ih bound ⟨y, inTail, strict⟩
      omega

/-- One baseline observation, finite signal support and integer-scaled utility.
    The supplied informed rule is optimal for each report. -/
theorem finiteInformationGain (Signal Action : Type) (reports : List Signal)
    (weight : Signal → Int) (payoff : Signal → Action → Int)
    (baseline : Action) (informed : Signal → Action)
    (nonnegative : ∀ z ∈ reports, 0 ≤ weight z)
    (optimal : ∀ z ∈ reports, ∀ a, payoff z a ≤ payoff z (informed z)) :
    (reports.map (fun z => weight z * payoff z baseline)).sum ≤
      (reports.map (fun z => weight z * payoff z (informed z))).sum :=
  sumMonotoneOn Signal reports _ _ (fun z hz =>
    Int.mul_le_mul_of_nonneg_left (optimal z hz baseline) (nonnegative z hz))

theorem finiteInformationStrictGain (Signal Action : Type) (reports : List Signal)
    (weight : Signal → Int) (payoff : Signal → Action → Int)
    (baseline : Action) (informed : Signal → Action)
    (nonnegative : ∀ z ∈ reports, 0 ≤ weight z)
    (optimal : ∀ z ∈ reports, ∀ a, payoff z a ≤ payoff z (informed z))
    (witness : ∃ z ∈ reports, 0 < weight z ∧ payoff z baseline < payoff z (informed z)) :
    (reports.map (fun z => weight z * payoff z baseline)).sum <
      (reports.map (fun z => weight z * payoff z (informed z))).sum := by
  apply sumStrictOn Signal reports
  · intro z hz
    exact Int.mul_le_mul_of_nonneg_left (optimal z hz baseline) (nonnegative z hz)
  · obtain ⟨z, hz, positive, strict⟩ := witness
    exact ⟨z, hz, Int.mul_lt_mul_of_pos_left strict positive⟩

end Coexistence

#print axioms Coexistence.upperBoundViolation
#print axioms Coexistence.intervalDominance
#print axioms Coexistence.estimateTransfer
#print axioms Coexistence.selectedExcludes
#print axioms Coexistence.viabilityMonotone
#print axioms Coexistence.ignoredSignal
#print axioms Coexistence.cumulativeStockBound
#print axioms Coexistence.classContinuityFailure
#print axioms Coexistence.selectionWithEstimationError
#print axioms Coexistence.sumMonotoneOn
#print axioms Coexistence.sumStrictOn
#print axioms Coexistence.finiteInformationGain
#print axioms Coexistence.finiteInformationStrictGain
