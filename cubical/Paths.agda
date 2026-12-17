{-# OPTIONS --cubical --safe --guardedness #-}
module Paths where

open import Cubical.Foundations.Prelude
open import Cubical.Foundations.Univalence using (ua)
open import Cubical.Data.Bool using (Bool; true; false; notEquiv; false≢true)
open import Cubical.Data.Empty using (⊥)

-- p. 19. Compare two identifications of Bool with itself.
swap : Bool ≡ Bool
swap = ua notEquiv

probe : (Bool ≡ Bool) → Bool
probe p = transport p false

stays : probe refl ≡ false
stays = refl

moves : probe swap ≡ true
moves = refl

distinct : (refl ≡ swap) → ⊥
distinct h = false≢true (cong probe h)

-- p. 26. A point and a generating loop define a higher inductive type.
data Circle : Type where
  base : Circle
  turn : base ≡ base

-- pp. 25–27. Carry a bit around that loop.
cover : Circle → Type
cover base = Bool
cover (turn i) = swap i

liftTurn : transport (cong cover turn) false ≡ true
liftTurn = refl

turnIsNotStill : (refl ≡ turn) → ⊥
turnIsNotStill h = distinct (cong (cong cover) h)

-- p. 25. A section would choose a bit unchanged by a circuit.
noSection : ((x : Circle) → cover x) → ⊥
noSection s = impossible (s base) (fromPathP along)
  where
  along : PathP (λ i → cover (turn i)) (s base) (s base)
  along i = s (turn i)

  impossible : (b : Bool) → transport swap b ≡ b → ⊥
  impossible true p = false≢true p
  impossible false p = false≢true (sym p)

-- p. 32. A pointwise comparison gives a path of functions.
pointwise : {A B : Type} {f g : A → B} → ((x : A) → f x ≡ g x) → f ≡ g
pointwise h i x = h x i

-- p. 32. For a continuously varying input, the whole comparison varies too.
-- At i = 0 and i = 1 we see h x and h y. At j = 0 and j = 1
-- we see the images of the input path under f and g.
square : {A B : Type} {f g : A → B} {x y : A}
       → (h : (a : A) → f a ≡ g a) → (p : x ≡ y)
       → PathP (λ i → f (p i) ≡ g (p i)) (h x) (h y)
square h p i j = h (p i) j

-- p. 21. A marked bit travels along the path of types.
open import Agda.Builtin.Sigma using (Σ; _,_)

marked : PathP (λ i → swap i) false true
marked = toPathP moves

pointed : Path (Σ Type (λ X → X)) (Bool , false) (Bool , true)
pointed i = swap i , marked i
