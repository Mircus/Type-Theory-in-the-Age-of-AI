/-
  Type Theory in the Age of AI / Lean 4.19.0
  Run from the root with lean lean/Workshop.lean. Only Lean's core is needed.
  Read the types first. Try each change in a copy of this file.
-/
namespace Workshop

-- pp. 6–8, Lab 1. The types rule out feeding b to f.
def lift {A B : Type} (f : A → B) (g : B → A) (h : A → A) : B → B :=
  fun b => f (h (g b))

theorem preservesId {A B : Type} (f : A → B) (g : B → A)
    (law : ∀ b, f (g b) = b) : lift f g id = id :=
  funext law

theorem chain (A B C : Prop) (f : A → B) (g : B → C) : A → C :=
  fun a => g (f a)

-- pp. 9–10, Lab 2. Given a section, ask for the missing value.
def choices : Bool → Type
  | false => Empty
  | true => Bool

def pair : Sigma choices := ⟨true, false⟩

theorem noSection (s : (b : Bool) → choices b) : False :=
  Empty.elim (s false)

-- pp. 11–12. Our definition recurses on the first input.
def plus : Nat → Nat → Nat
  | 0, n => n
  | Nat.succ m, n => Nat.succ (plus m n)

theorem leftZero (n : Nat) : plus 0 n = n := rfl

theorem rightZero (n : Nat) : plus n 0 = n := by
  induction n with
  | zero => rfl
  | succ m ih => exact congrArg Nat.succ ih

def move {A : Type} (B : A → Type) {x y : A} (p : x = y) (b : B x) : B y :=
  p ▸ b

def castIndex (n : Nat) (i : Fin (plus n 0)) : Fin n :=
  move Fin (rightZero n) i

-- pp. 15, 19 and 31, Lab 3. Maps on bits, not paths in a univalent universe.
def flip : Bool → Bool
  | true => false
  | false => true

theorem cancel (x : Bool) : flip (flip x) = x := by cases x <;> rfl

theorem noFixedPoint (x : Bool) : flip x ≠ x := by cases x <;> decide

theorem twice : (fun x => flip (flip x)) = id := funext cancel

theorem triangleFails : ¬ (∀ x, flip (flip x) = flip x) := by
  intro h
  exact noFixedPoint (flip false) (h false)

-- pp. 22–23. Each entry is a complete hidden unit. Renaming preserves the sum.
def network (u v : Int → Int) (x : Int) : Int := u x + v x

theorem swapUnits (u v : Int → Int) : network u v = network v u :=
  funext (fun x => Int.add_comm (u x) (v x))

-- p. 24. A single winning label cannot respect the swap at a tie.
theorem noSingleWinner (pick : Int → Int → Bool)
    (law : ∀ a b, pick b a = flip (pick a b)) : False :=
  noFixedPoint (pick 3 3) (law 3 3).symm

-- A set is given by its membership predicate. The first label is false.
def winner (a b : Int) (i : Bool) : Prop :=
  match i with
  | false => b ≤ a
  | true => a ≤ b

theorem winnersMove (a b : Int) (i : Bool) :
    winner b a (flip i) ↔ winner a b i := by cases i <;> rfl

theorem bothAtTie (a : Int) (i : Bool) : winner a a i := by
  cases i <;> exact Int.le_refl a

-- p. 34, Lab 5. A verified implementation of the weak contract.
def ordered : List Nat → Prop
  | [] => True
  | [_] => True
  | a :: b :: xs => a ≤ b ∧ ordered (b :: xs)

def badSort (_ : List Nat) : List Nat := []

theorem passesWeak (xs : List Nat) : ordered (badSort xs) := True.intro

theorem failsLength : (badSort [3,1,3]).length ≠ [3,1,3].length := by decide

-- pp. 36–37, Lab 6. Name witnesses before asserting existence.
def legal (a b c : Bool) : Prop :=
  (a = true ∧ b = false ∧ c = false) ∨
  (a = false ∧ b = true ∧ c = false) ∨
  (a = false ∧ b = false ∧ c = true)

theorem differentRescues :
    (∃ c, legal false false c) ∧ (∃ b, legal false b false) ∧
    (∃ a, legal a false false) ∧ ¬legal false false false := by
  unfold legal
  exact ⟨⟨true, by decide⟩, ⟨true, by decide⟩, ⟨true, by decide⟩, by decide⟩

-- Compare with cubical/Paths.agda. Lean's ordinary equality lives in Prop.
theorem sameProof {A : Type} {a b : A} (p q : a = b) : p = q := rfl

#print axioms Workshop.chain
#print axioms Workshop.twice
#print axioms Workshop.differentRescues
#print axioms Workshop.sameProof
#eval lift (fun n : Nat => n / 2) (fun n => n * 2) Nat.succ 3
#eval badSort [3,1,3]
end Workshop
