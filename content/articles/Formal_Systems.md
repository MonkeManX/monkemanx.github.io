---
title: 'Exercises for Formal Systems'
date: 2026-11-24 16:00:00
tags: ["Logic"]
draft: True
---

The following is a sheet of formal system exercises and their solutions. It is a mix of problems taken from old exams and practice sheets from the [KIT](https://www.kit.edu/english/) *"[Formale Systeme](https://formal.kastel.kit.edu/teaching/FormSysWS2627/)"* lecture.


## Exercises with Unconfirmed Solution

This section contains only problems without official solutions, solutions were checked using AI.

### Exercise 1 (Propositional Logic)

We consider equivalence chains of the form

$$
\varphi_n := P_1 \leftrightarrow P_2 \leftrightarrow \cdots \leftrightarrow P_n.\
$$

**(a)** No parentheses have been written. Which property is the reason for this? How can this property be demonstrated?

**(b)** Given an equivalence chain over literals (rather than atoms) with an even number of negations, the negations can be removed, yielding an equivalent formula. Why?

**(c)** How many clauses does the CNF (Conjunctive Normal Form) of \\(\varphi_n\\) have, depending on \\(n\\)?

**(d)** What does the reduced Shannon graph for \\(\varphi_n\\) look like?

**(e)** Let \\(g_n : \\{W,F\\}^n \rightarrow \\{W,F\\}\\) be defined by

\\[ g_n(v_1,\ldots,v_n) = W \quad \text{iff} \quad \left|\\{i \mid v_i = F\\}\right| \equiv 0 \pmod 2. \\]

Show that the Boolean function \\(f\_{\varphi_n}\\) induced by \\(\varphi_n\\) satisfies

\\[ f\_{\varphi_n} = g_n. \\]


{{< details "Important Definition" "true" >}}

- **Atom:** An atomic formula that cannot be split further i.e. a propositional variable. *Examples: \(P\), \(Q\), \(R\) (or \(M(x,y)\) in predicate logic)*
- **Literal:** An atom or the negation of an atom, so exactly two forms exist per atom. *Examples: \(P\), \(\neg P\), \(Q\), \(\neg Q\)*
- **Klausel (clause):** A disjunction (OR) of literals, true as soon as at least one literal is true. *Examples: \(P \vee \neg Q \vee R\), \(\neg P \vee Q\), \(P\) alone, empty clause \(\square\) (always false)*
- **KNF (conjunctive normal form):** A conjunction (AND) of clauses, built entirely with \(\vee\) inside brackets and \(\wedge\) outside.  *Examples: \((P \vee \neg Q) \wedge (\neg P \vee R)\), \((P \vee Q) \wedge (\neg P \wedge \neg Q)\), \((P \vee \neg P) \wedge Q\)*
- **DNF (disjunctive normal form):** The mirror image of KNF, a disjunction (OR) of conjunctions (AND) of literals, called terms.  *Examples: \((P \wedge \neg Q) \vee (\neg P \wedge R)\), \((P \wedge Q) \vee \neg R\), \((P \wedge \neg P) \vee Q\)*

{{< /details >}}

{{< details "Solution a)" "false" >}}

The reason is that the equivalence operator \\(\leftrightarrow\\) is **associative**.

This means that the placement of parentheses does not affect the truth value of the formula:

\\[ (A \leftrightarrow B) \leftrightarrow C \equiv A \leftrightarrow (B \leftrightarrow C). \\]

**How do we prove associativity?**

We can show it using a truth table:

| \\(A\\) | \\(B\\) | \\(C\\) | \\((A \leftrightarrow B)\leftrightarrow C\\) | \\(A\leftrightarrow(B\leftrightarrow C)\\) |
| ------- | ------- | ------- | -------------------------------------------- | ------------------------------------------ |
| W       | W       | W       | W                                            | W                                          |
| W       | W       | F       | F                                            | F                                          |
| W       | F       | W       | F                                            | F                                          |
| W       | F       | F       | W                                            | W                                          |
| F       | W       | W       | F                                            | F                                          |
| F       | W       | F       | W                                            | W                                          |
| F       | F       | W       | W                                            | W                                          |
| F       | F       | F       | F                                            | F                                          |

Both expressions have identical truth values in every case. Therefore,

\\[ (A \leftrightarrow B) \leftrightarrow C \equiv A \leftrightarrow (B \leftrightarrow C). \\]

By repeatedly applying associativity, we can omit parentheses in an arbitrary equivalence chain.

**Alternative proof using XOR:**

The equivalence operator can be expressed using exclusive OR:

\\[ A \leftrightarrow B \equiv \neg(A \oplus B). \\]

Since XOR is associative, equivalence is also associative:

\\[ (A \leftrightarrow B)\leftrightarrow C \equiv A\leftrightarrow(B\leftrightarrow C). \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

The key property is that **two negations cancel each other out**:

\\[ \neg(\neg P) \equiv P. \\]

Consider an equivalence chain over literals. Each literal is either an atom \\(P_i\\) or its negation \\(\neg P_i\\).

The equivalence operator is insensitive to an even number of negations. In particular:

\\[ (\neg A) \leftrightarrow (\neg B) \equiv A \leftrightarrow B. \\]

This follows directly from the definition of equivalence: two propositions are equivalent if they have the same truth value. Negating both propositions preserves whether their truth values agree.

Therefore, whenever an equivalence chain contains an even number of negations, they can be removed in pairs without changing the formula's truth value.

More formally, since equivalence is associative, we can write the chain as:

\\[ L_1 \leftrightarrow L_2 \leftrightarrow \cdots \leftrightarrow L_n. \\]

Negating an even number of literals does not change the resulting equivalence. Thus, the chain is equivalent to the same chain with all negations removed.

{{< /details >}}


{{< details "Solution c)" "false" >}}

### **(c) Number of clauses in the CNF**

To obtain the CNF, we construct one clause for every assignment that makes \\(\varphi_n\\) false. Each clause is false for exactly one assignment and therefore excludes that assignment.

From the definition of the equivalence chain, \\(\varphi_n\\) is true if and only if the number of false variables is even. Consequently, it is false if the number of false variables is odd.

There are \\(2^n\\) possible assignments in total. Exactly half of them have an odd number of false variables. This can be seen by flipping the truth value of the first variable: every assignment with even parity is paired with exactly one assignment with odd parity.

Thus, the number of assignments with odd parity is

\\[ \frac{2^n}{2}=2^{n-1}. \\]

Since we need one clause for each assignment that makes the formula false, the resulting canonical CNF contains

\\[ \boxed{2^{n-1}\text{ clauses}.} \\]

{{< /details >}}


{{< details "Solution d)" "false" >}}

The Shannon graph (or Binary Decision Diagram, BDD) represents the Boolean function by testing variables one after another.

For each variable \\(P_i\\), we have two outgoing edges:

- \\(W\\): the variable is true.
- \\(F\\): the variable is false.

Recall that \\(\varphi_n\\) is true if and only if the number of false variables is even.

The key observation is that we only need to remember the **parity** of the number of false variables encountered so far.

Therefore, we need only two different non-terminal nodes at each level:

- \\(E\\): an even number of false variables so far.
- \\(O\\): an odd number of false variables so far.

The transitions are:

| Current node | \\(P_i=W\\) | \\(P_i=F\\) |
| ------------ | ----------- | ----------- |
| \\(E\\)      | \\(E\\)     | \\(O\\)     |
| \\(O\\)      | \\(O\\)     | \\(E\\)     |

Initially, we start in state \\(E\\), since zero false variables is even.

After processing all \\(n\\) variables:

- \\(E\\) leads to terminal \\(1\\) (true).
- \\(O\\) leads to terminal \\(0\\) (false).

**Structure of the reduced Shannon graph:**

Parity-state representation

**Start: E (even)**

For each variable \\(P_i\\):

**E**

W → E

F → O

**O**

W → O

F → E

After \\(P_n\\)

**1 (true)**

Even parity

**0 (false)**

Odd parity

The graph therefore has two parity states per variable level (with the initial and terminal nodes), rather than an exponentially growing number of nodes.

**Important:** In the actual reduced ordered Shannon graph, nodes are merged whenever their remaining Boolean functions are identical. The two parity states remain distinct, because their outputs are opposite for every remaining assignment.

{{< /details >}}


{{< details "Solution e)" "false" >}}


We prove the statement by induction over \\(n\\).

**Base case (**\\(n=1\\)**):**

For one variable, we have

\\[ \varphi_1=P_1. \\]

Thus,

\\[ f\_{\varphi_1}(v_1)=W \iff v_1=W. \\]

This is exactly the definition of \\(g_1\\), since zero false variables is even. Therefore,

\\[ f\_{\varphi_1}=g_1. \\]

**Inductive step:**

Assume that the statement holds for \\(n-1\\), meaning

\\[ f\_{\varphi\_{n-1}}(v_1,\ldots,v\_{n-1})=W \\]

if and only if the number of false variables among \\(v_1,\ldots,v\_{n-1}\\) is even.

We know that

\\[ \varphi_n=\varphi\_{n-1}\leftrightarrow P_n. \\]

A biconditional is true exactly when both operands have the same truth value.

We distinguish two cases:

1\. **If&#x20;**\\(v_n=W\\)**:**

The value of \\(\varphi_n\\) is the same as the value of \\(\varphi\_{n-1}\\). The number of false variables does not change, so its parity remains the same.

2\. **If&#x20;**\\(v_n=F\\)**:**

The value of \\(\varphi_n\\) is the opposite of the value of \\(\varphi\_{n-1}\\). The number of false variables increases by one, so its parity changes.

In both cases, \\(\varphi_n\\) is true exactly when the total number of false variables among \\(v_1,\ldots,v_n\\) is even.

Therefore,

\\[ f\_{\varphi_n}(v_1,\ldots,v_n)=W \iff \left|\\{i\mid v_i=F\\}\right|\equiv 0\pmod 2. \\]

This is precisely the definition of \\(g_n\\). Hence,

\\[ \boxed{f\_{\varphi_n}=g_n.} \\]

Thus, the statement holds for all \\(n\in\mathbb{N}\\) by mathematical induction.

📚practice another induction proofTap to set up

{{< /details >}}


### Exercise 2 (Shannon-Graph)

Give the reduced Shannon graph (OBDD) that is equivalent to the Shannon formula

\\[ sh(P_3,P_2,P_1) \\]

and respects the ordering

\\[ P_1 < P_2 < P_3 \\]

of the propositional variables.


{{< details "Solution" "false" >}}

The Shannon expansion of a Boolean function with respect to variable \\(P\\) is

\\[ sh(P,f_1,f_0)=(P\land f_1)\lor(\neg P\land f_0). \\]

Therefore,

\\[ sh(P_3,P_2,P_1) = (P_3\land P_2)\lor(\neg P_3\land P_1). \\]

We want to construct the reduced OBDD respecting the variable ordering

\\[ P_1\<P_2\<P_3. \\]

### **Step 1: Start with&#x20;**\\(P_1\\)

Apply Shannon expansion with respect to \\(P_1\\).

- If \\(P_1=W\\), the function becomes \\(P_3\\).
- If \\(P_1=F\\), the function becomes \\(P_3\land P_2\\).

Thus:

\\[ f= \begin{cases} P_3 & P_1=W,\\\ P_2\land P_3 & P_1=F. \end{cases} \\]

### **Step 2: Expand with respect to&#x20;**\\(P_2\\)

For the \\(P_1=W\\) branch, the function is simply \\(P_3\\), so we can skip \\(P_2\\).

For the \\(P_1=F\\) branch:

- If \\(P_2=W\\), the function becomes \\(P_3\\).
- If \\(P_2=F\\), the function becomes \\(F\\).

### **Step 3: Expand with respect to&#x20;**\\(P_3\\)

The remaining functions are:

- \\(P_3\\): true if \\(P_3=W\\), false if \\(P_3=F\\).
- \\(F\\): always false.

### **Step 4: Reduced OBDD**


{{< img src="/attachments/formsys/exc2.svg" width="70%" >}}

{{< /details >}}


### Exercise 3 (Shannon-Graph)

Give the reduced Shannon graphs (OBDDs) for the following two propositional logic (AL) formulas, respecting the variable ordering \(A < B < C\):

- \(\varphi := A \lor B\)
- \(\psi := \neg(A \land C)\)

Construct a Shannon graph for the conjunction \(\varphi \land \psi\) from these, and derive the CNF from the resulting graph.



{{< details "Solution e)" "false" >}}


We need to construct the reduced OBDDs for

\\[ \varphi = A \lor B \\]

and

\\[ \psi = \neg(A \land C) \\]

under the variable ordering \\(A < B < C\\), then construct the Shannon graph for \\(\varphi \land \psi\\) and derive a CNF from it.

## **a) OBDD for&#x20;**\\(\varphi = A \lor B\\)

We follow the variable ordering \\(A < B < C\\).

- If \\(A = 1\\), then \\(\varphi = 1\\), regardless of \\(B\\).
- If \\(A = 0\\), then \\(\varphi = B\\).

Thus, the root node is \\(A\\). Its 1-edge leads directly to the terminal \\(1\\), and its 0-edge leads to node \\(B\\).

- If \\(B = 1\\), then \\(\varphi = 1\\).
- If \\(B = 0\\), then \\(\varphi = 0\\).

The reduced OBDD for \\(\varphi\\) is therefore:

```mermaid
flowchart TD
    A((A))
    B((B))
    T1([1])
    T0([0])
    A -->|1| T1
    A -->|0| B
    B -->|1| T1
    B -->|0| T0
```

## **b) OBDD for&#x20;**\\(\psi = \neg(A \land C)\\)

Using De Morgan's law:

\\[ \psi = \neg A \lor \neg C \\]

We consider the variable ordering \\(A < B < C\\). Since \\(B\\) does not occur in the formula, it is omitted from the graph.

- If \\(A = 0\\), then \\(\psi = 1\\), regardless of \\(C\\).
- If \\(A = 1\\), then \\(\psi = \neg C\\).

Thus, the root is \\(A\\). Its 0-edge leads directly to the terminal \\(1\\), while its 1-edge leads to node \\(C\\).

- If \\(C = 0\\), then \\(\psi = 1\\).
- If \\(C = 1\\), then \\(\psi = 0\\).

The reduced OBDD for \\(\psi\\) is:

```mermaid
flowchart TD
    A((A))
    C((C))
    T1([1])
    T0([0])
    A -->|0| T1
    A -->|1| C
    C -->|0| T1
    C -->|1| T0
```

## **c) Shannon graph for&#x20;**\\(\varphi \land \psi\\)

We combine the two formulas:

\\[ \begin{aligned} \varphi \land \psi &= (A \lor B) \land \neg(A \land C)\\\ &= (A \lor B) \land (\neg A \lor \neg C) \end{aligned} \\]

We examine the two branches of the root node \\(A\\).

- Case \\(A=0\\): The formula simplifies to \\(B\\), since \\(\varphi = B\\) and \\(\psi = 1\\).
- Case \\(A=1\\): The formula simplifies to \\(\neg C\\), since \\(\varphi = 1\\) and \\(\psi = \neg C\\).

Therefore, the combined Shannon graph is:

```mermaid
flowchart TD
    A((A))
    B((B))
    C((C))
    T1([1])
    T0([0])

    A -->|0| B
    A -->|1| C
    B -->|0| T0
    B -->|1| T1
    C -->|0| T1
    C -->|1| T0
```

## **d) Deriving the CNF from the graph**

We derive the CNF by considering all paths from the root to the terminal \\(0\\). Each such path corresponds to a clause that excludes the assignment represented by that path.

Path 1: \\(A=0, B=0\\)

This path reaches terminal \\(0\\). The corresponding clause is:

\\[ A \lor B \\]

Path 2: \\(A=1, C=1\\)

This path also reaches terminal \\(0\\). The corresponding clause is:

\\[ \neg A \lor \neg C \\]

Combining both clauses yields the CNF:

\\[ \boxed{ (A \lor B) \land (\neg A \lor \neg C) } \\]

This is the CNF of \\(\varphi \land \psi\\).

{{< /details >}}



### Exercise 4 (Propositional Logic)

A game piece initially stands at position \\(0\\) on a number line with integer positions \\(0,\ldots,10\\). On each turn, it may either move 2 positions to the right or 4 positions to the left. Moves that take it outside the range \\(0,\ldots,10\\) are not allowed. Can the piece ever reach position \\(5\\)?

We model a position using the propositional signature

\\[ \Sigma = \\{P_0,\ldots,P\_{10}\\}, \\]

where \\(P_i\\) means that the piece is at position \\(i\\). Thus, in a valid state, exactly one of these atoms is true. For the pre-state and post-state, we use two disjoint copies of \\(\Sigma\\) and \\(\Sigma' = \\{P'\_0,\ldots,P'\_{10}\\}\\).

**(a)** Give a propositional logic formula \\(\mathit{Init} \in \mathrm{For}\_\Sigma\\) for the initial state and a propositional logic formula \\(\mathit{Tr} \in \mathrm{For}\_{\Sigma \cup \Sigma'}\\) for the transition relation of the game. The models of \\(\mathit{Tr}\\) should correspond exactly to the permitted transitions between valid states. You may use indexed conjunctions and disjunctions.

**(b)** Use four disjoint copies \\(\Sigma^{(0)}, \Sigma^{(1)}, \Sigma^{(2)}, \Sigma^{(3)}\\) of \\(\Sigma\\), where \\(\Sigma^{(k)}\\) describes the state after \\(k\\) moves.

Give a formula schematically, using \\(\mathit{Init}\\) and \\(\mathit{Tr}\\), that is satisfiable if and only if the piece is at position \\(5\\) after three moves.

**(c)** Decompose the formula from (b) into \\(A \land B\\), where \\(A\\) describes the initial state and the first two moves, and \\(B\\) describes the third move and the target condition.

Justify why \\(A \land B\\) is unsatisfiable and determine the universal interpolant \\(U\\) of \\(A\\) over the shared signature \\(\Sigma^{(2)}\\).

Which positions does \\(U\\) describe? What conclusion about the reachability of position \\(5\\) after three moves follows from this?

**(d)** Give a strictly weaker interpolant \\(C\\) over \\(\Sigma^{(2)}\\) that suffices for the same conclusion, i.e., \\(U \models C\\), but \\(C \not\models U\\).

Choose \\(C\\) such that, after renaming the variables back to \\(\Sigma\\), it is also an inductive invariant of the game: it holds initially and is preserved by every permitted move.

Use this to justify whether the piece can reach position \\(5\\) after an arbitrary number of moves.




{{< details "Solution a)" "false" >}}


**1. Initial state**

Initially, the piece is at position \\(0\\). Therefore, \\(P_0\\) is true and every other atom is false:

\\[ \boxed{ \mathit{Init} := P_0 \land \bigwedge\_{i=1}^{10}\neg P_i } \\]

**2. Transition relation**

Encode the fact that exactly one position is occupied in the pre-state and post-state.

\\[ \mathit{Valid}(\Sigma) := \left(\bigvee\_{i=0}^{10}P_i\right) \land \bigwedge\_{0\leq i\<j\leq10}(\neg P_i\lor\neg P_j) \\]

Similarly, for the post-state:

\\[ \mathit{Valid}(\Sigma') := \left(\bigvee\_{i=0}^{10}P'\_i\right) \land \bigwedge\_{0\leq i\<j\leq10}(\neg P'\_i\lor\neg P'\_j) \\]

Next, we encode the permitted moves. From position \\(i\\), the piece can move to \\(i+2\\) if \\(i+2\leq10\\), or to \\(i-4\\) if \\(i-4\geq0\\).

Thus:

\\[ \boxed{ \begin{aligned} \mathit{Tr}:={}&\mathit{Valid}(\Sigma) \land\mathit{Valid}(\Sigma')\\\ &\land\bigvee\_{i=0}^{10} \left( P_i\land \left( \begin{array}{ll} P'\_{i+2} & \text{if }i+2\leq10\\\ \lor P'\_{i-4} & \text{if }i-4\geq0 \end{array} \right) \right) \end{aligned} } \\]

More formally:

\\[ \boxed{ \begin{aligned} \mathit{Tr}:={}&\mathit{Valid}(\Sigma) \land\mathit{Valid}(\Sigma')\\\ &\land\bigvee\_{i=0}^{10} \left( P_i\land \left( \bigvee\_{\substack{j\in\\{i+2,i-4\\}\\\0\leq j\leq10}} P'\_j \right) \right) \end{aligned} } \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

We have four states:

- \\(\Sigma^{(0)}\\): Initial state (after 0 moves).
- \\(\Sigma^{(1)}\\): State after the first move.
- \\(\Sigma^{(2)}\\): State after the second move.
- \\(\Sigma^{(3)}\\): State after the third move.

Hence

\\[ \boxed{ \begin{aligned} \varphi := {}& \mathit{Init}(\Sigma^{(0)})\\\ &\land \mathit{Tr}(\Sigma^{(0)},\Sigma^{(1)})\\\ &\land \mathit{Tr}(\Sigma^{(1)},\Sigma^{(2)})\\\ &\land \mathit{Tr}(\Sigma^{(2)},\Sigma^{(3)})\\\ &\land P_5^{(3)} \end{aligned} } \\]

Here, \\(P_5^{(3)}\\) expresses that the piece is at position \\(5\\) after three moves.

{{< /details >}}


{{< details "Solution c)" "false" >}}

**Decomposition and universal interpolation**

We decompose the formula from (b) into \\(A \land B\\), where \\(A\\) describes the initial state and the first two transitions, while \\(B\\) describes the third transition and the target condition:

\\[ \begin{aligned} A := {}& \mathit{Init}(\Sigma^{(0)}) \land \mathit{Tr}(\Sigma^{(0)},\Sigma^{(1)})\\\ &\land \mathit{Tr}(\Sigma^{(1)},\Sigma^{(2)}) \end{aligned} \\]

\\[ B := \mathit{Tr}(\Sigma^{(2)},\Sigma^{(3)}) \land P_5^{(3)} \\]

The shared signature of \\(A\\) and \\(B\\) is \\(\Sigma^{(2)}\\).

**Unsatisfiability of&#x20;**\\(A \land B\\)**.**

Starting at position \\(0\\), the possible positions after each move are:

\\[ \begin{aligned} S_0 &= \\{0\\},\\\ S_1 &= \\{2\\},\\\ S_2 &= \\{0,4\\},\\\ S_3 &= \\{2,6\\}. \end{aligned} \\]

Since position \\(5\\) is not among the possible positions after three moves, the formula \\(A \land B\\) is unsatisfiable.

**Universal interpolant.**

The universal interpolant \\(U\\) of \\(A\\) over the shared signature \\(\Sigma^{(2)}\\) describes exactly the states that are reachable after the first two moves. Since the possible positions are \\(0\\) and \\(4\\), we obtain:

\\[ \boxed{U := P_0^{(2)} \lor P_4^{(2)}} \\]

By construction, \\(A \models U\\), and \\(U\\) is the strongest consequence of \\(A\\) expressible over the shared signature.

Furthermore, neither position described by \\(U\\) allows a transition to position \\(5\\): from position \\(0\\), the only permitted move is to position \\(2\\), while from position \\(4\\), the possible moves lead to positions \\(0\\) and \\(6\\). Hence,

\\[ U \land B \models \bot. \\]

Thus, the piece cannot reach position \\(5\\) after exactly three moves.


{{< /details >}}


{{< details "Solution d)" "false" >}}

We construct a strictly weaker interpolant \\(C\\) over the shared signature \\(\Sigma^{(2)}\\) such that

\\[ U \models C \qquad\text{and}\qquad C \not\models U. \\]

Furthermore, after renaming the variables back to \\(\Sigma\\), \\(C\\) should be an inductive invariant of the game.

Since the universal interpolant is

\\[ U := P_0^{(2)} \lor P_4^{(2)}, \\]

we choose \\(C\\) to express that the piece occupies an even position:

\\[ \boxed{ C := \bigvee\_{\substack{0\leq i\leq 10\\\ i\text{ even}}} P_i^{(2)} } \\]

Expanding the disjunction gives

\\[ C := P_0^{(2)}\lor P_2^{(2)}\lor P_4^{(2)} \lor P_6^{(2)}\lor P_8^{(2)}\lor P\_{10}^{(2)}. \\]

Since both positions described by \\(U\\) are even, we have \\(U\models C\\). However, \\(C\not\models U\\), since, for example, a state in which \\(P_2^{(2)}\\) is true satisfies \\(C\\) but not \\(U\\). Thus, \\(C\\) is strictly weaker than \\(U\\).

An inductive invariant must satisfy two conditions:

1. It holds in the initial state.
2. It is preserved by every permitted transition.

First, the initial state satisfies \\(C\\), since the piece starts at position \\(0\\), which is even:

\\[ \mathit{Init}\models C. \\]

Second, we show that \\(C\\) is preserved by every transition. Every permitted move changes the position either by \\(+2\\) or by \\(-4\\). Both operations preserve parity. Therefore, an even position always leads to another even position:

\\[ \mathit{Tr}(\Sigma,\Sigma') \land C(\Sigma) \models C(\Sigma'). \\]

Hence, \\(C\\) is an inductive invariant of the game.

Since the piece starts at an even position and every permitted move preserves parity, it can only ever occupy even positions. Position \\(5\\) is odd and therefore cannot be reached, regardless of the number of moves.

Thus,

\\[ \boxed{ \forall n\geq 0:\quad \neg P_5^{(n)} } \\]

The piece can never reach position \\(5\\), even after an arbitrary number of moves.

{{< /details >}}



### Exercise 5 (Marking Algorithm)

Determine whether the following Horn formulas are satisfiable. Use the marking algorithm introduced in the lecture. If a formula is satisfiable, give a model.

For part (d), first rewrite the formula in implication notation.

**(a)**

\\[ \begin{aligned} \varphi_a := {}& (P_1 \land P_2 \rightarrow P_3)\\\ &\land (P_1 \land P_3 \rightarrow P_4)\\\ &\land P_1\\\ &\land (P_2 \rightarrow P_4)\\\ &\land P_3 \end{aligned} \\]

**(b)**

\\[ \begin{aligned} \varphi_b := {}& P_5\\\ &\land (P_2 \land P_4 \rightarrow \bot)\\\ &\land (P_5 \rightarrow P_1)\\\ &\land (P_2 \land P_5 \rightarrow P_4)\\\ &\land (P_1 \rightarrow P_2) \end{aligned} \\]

**(c)**

\\[ \begin{aligned} \varphi_c := {}& (P_3 \rightarrow \bot)\\\ &\land (P_1 \rightarrow P_4)\\\ &\land (P_2 \land P_4 \rightarrow P_3)\\\ &\land (P_4 \rightarrow P_5) \end{aligned} \\]

**(d)**

\\[ \begin{aligned} \varphi_d := {}& A\\\ &\land (\neg A \lor B)\\\ &\land (\neg B \lor \neg C \lor D)\\\ &\land \neg E\\\ &\land (\neg A \lor \neg C)\\\ &\land D \end{aligned} \\]



{{< details "Solution a)" "false" >}}


We start by marking all propositions that occur as facts, meaning propositions that must be true:

\\[ \boxed{P_1,\ P_3} \\]

Now repeatedly apply the implication rules whose antecedents are all marked.

1. \\(P_1 \land P_2 \rightarrow P_3\\): Cannot apply because \\(P_2\\) is not marked.
2. \\(P_1 \land P_3 \rightarrow P_4\\): Both antecedents are marked, so mark \\(P_4\\).
3. \\(P_2 \rightarrow P_4\\): Cannot apply because \\(P_2\\) is not marked.

**Result:** The formula is satisfiable.

\\[ \boxed{ P_1 = \text{true},\quad P_2 = \text{false},\quad P_3 = \text{true},\quad P_4 = \text{true} } \\]

Thus, one satisfying model is:

\\[ \boxed{M = \\{P_1,P_3,P_4\\}} \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}


Mark all propositions occurring as facts:

\\[ P_5 \\]

Apply the implications:

1. \\(P_5 \rightarrow P_1\\): Mark \\(P_1\\).
2. \\(P_1 \rightarrow P_2\\): Mark \\(P_2\\).
3. \\(P_2 \land P_5 \rightarrow P_4\\): Both antecedents are marked, so mark \\(P_4\\).

Check for a contradiction:

\\[ P_2 \land P_4 \rightarrow \bot \\]

Both \\(P_2\\) and \\(P_4\\) are marked. Therefore, this implication produces a contradiction.

**Unsatisfiable**

{{< /details >}}


{{< details "Solution c)" "false" >}}

We have

\\[ \begin{aligned} P_3 &\rightarrow \bot\\\ P_1 &\rightarrow P_4\\\ P_2 \land P_4 &\rightarrow P_3\\\ P_4 &\rightarrow P_5 \end{aligned} \\]

Initialize the marking algorithm:

There are no facts: nothing gets marked.

Check for contradiction:

The rule

\\[ P_3 \rightarrow \bot \\]

does not produce a contradiction because \\(P_3\\) is not marked.

Construct a model:

All propositions are unmarked, so assign all of them `false`:

\\[ \boxed{M = \emptyset} \\]

This satisfies every implication.

{{< /details >}}


{{< details "Solution d)" "false" >}}

**Rewrite the formula in implication notation:**

Original formula:

\\[ \begin{aligned} \varphi_d := {}& A\\\ &\land (\neg A \lor B)\\\ &\land (\neg B \lor \neg C \lor D)\\\ &\land \neg E\\\ &\land (\neg A \lor \neg C)\\\ &\land D \end{aligned} \\]

Implication notation:

\\[ \boxed{ \begin{aligned} \varphi_d := {}& A\\\ &\land (A \rightarrow B)\\\ &\land (B \land C \rightarrow D)\\\ &\land \neg E\\\ &\land (A \land C \rightarrow \bot)\\\ &\land D \end{aligned} } \\]


**Initialize the marking algorithm:**

Mark all propositions that occur as facts:

\\[ \boxed{A,\ D,\ \neg E} \\]

**Apply the implications:**

- \\(A \rightarrow B\\): Since \\(A\\) is marked, mark \\(B\\).
- \\(B \land C \rightarrow D\\): Cannot apply because \\(C\\) is not marked.
- \\(A \land C \rightarrow \bot\\): Cannot apply because \\(C\\) is not marked.

No further propositions can be marked.

**Check for contradiction**

No implication with conclusion \\(\bot\\) has all its antecedents marked. Therefore, no contradiction occurs.

**Construct a model**

Assign `true` to all marked propositions and `false` to all unmarked propositions:

\\[ \boxed{ \begin{aligned} A &= \text{true}\\\ B &= \text{true}\\\ C &= \text{false}\\\ D &= \text{true}\\\ E &= \text{false} \end{aligned} } \\]

Equivalently, the model is:

\\[ \boxed{M = \\{A,B,D\\}} \\]

Therefore:

\\[ \boxed{\varphi_d \text{ is satisfiable.}} \\]

{{< /details >}}



### Exercise 6 (Propositional Logic)

The (propositional logic) clause set \\(S\\) consists of the following clauses:

\\[ \begin{aligned} (1)\quad &\\{P,Q,T\\}\\\ (2)\quad &\\{\neg P\\}\\\ (3)\quad &\\{\neg Q,R\\}\\\ (4)\quad &\\{\neg R,S\\}\\\ (5)\quad &\\{\neg R,\neg S,T\\}\\\ (6)\quad &\\{\neg R,P,\neg T\\}\\\ (7)\quad &\\{R,\neg T\\} \end{aligned} \\]

Show using the Davis–Putnam procedure that&#x20;**\\(S\\)**&#x20;is unsatisfiable.


{{< details "Solution" "false" >}}


We are given the following propositional clause set:

\\[ S= \left\\{ \begin{array}{ll} (1)&\\{P,Q,T\\}\\\ (2)&\\{\neg P\\}\\\ (3)&\\{\neg Q,R\\}\\\ (4)&\\{\neg R,S\\}\\\ (5)&\\{\neg R,\neg S,T\\}\\\ (6)&\\{\neg R,P,\neg T\\}\\\ (7)&\\{R,\neg T\\} \end{array} \right\\} \\]

We show that \\(S\\) is unsatisfiable using the DPLL procedure.

**1. First unit propagation**

Initially, we have the unit clause:

\\[ \\{\neg P\\} \\]

Therefore, we set \\(P=\text{false}\\) and calculate:

\\[ S_1=\operatorname{red}\_{\\{\neg P\\}}(S) \\]

We apply the following rules:

- Remove every clause containing \\(\neg P\\).
- Remove \\(P\\) from every remaining clause containing \\(P\\).

In particular, clause (6) becomes:

\\[ \\{\neg R,P,\neg T\\} \quad\longrightarrow\quad \\{\neg R,\neg T\\} \\]

The resulting clause set is:

\\[ S_1= \left\\{ \begin{array}{ll} (1)&\\{Q,T\\}\\\ (3)&\\{\neg Q,R\\}\\\ (4)&\\{\neg R,S\\}\\\ (5)&\\{\neg R,\neg S,T\\}\\\ (6)&\\{\neg R,\neg T\\}\\\ (7)&\\{R,\neg T\\} \end{array} \right\\} \\]

**2. Branch on&#x20;**\\(Q\\)

The resulting clause set contains no unit clauses.

Therefore, we choose an arbitrary atom, in this case \\(Q\\), and branch into two cases:

\\[ S\_{1,0}=S_1\cup\\{\\{\neg Q\\}\\} \\]

\\[ S\_{1,1}=S_1\cup\\{\\{Q\\}\\} \\]

We need to investigate both branches.

**3. First branch:&#x20;**\\(Q=\text{false}\\)

We start with:

\\[ S\_{1,0}= \left\\{ \begin{array}{ll} (1)&\\{Q,T\\}\\\ (3)&\\{\neg Q,R\\}\\\ (4)&\\{\neg R,S\\}\\\ (5)&\\{\neg R,\neg S,T\\}\\\ (6)&\\{\neg R,\neg T\\}\\\ (7)&\\{R,\neg T\\}\\\ (8)&\\{\neg Q\\} \end{array} \right\\} \\]

We have the unit clause \\(\\{\neg Q\\}\\).

Applying unit propagation:

- Remove clause (3), because it contains \\(\neg Q\\).
- Remove \\(Q\\) from clause (1).

We obtain:

\\[ S_2= \left\\{ \begin{array}{ll} (1)&\\{T\\}\\\ (4)&\\{\neg R,S\\}\\\ (5)&\\{\neg R,\neg S,T\\}\\\ (6)&\\{\neg R,\neg T\\}\\\ (7)&\\{R,\neg T\\} \end{array} \right\\} \\]

Now we have another unit clause:

\\[ \\{T\\} \\]

We set \\(T=\text{true}\\) and propagate:

- Remove clauses (1) and (5), since both contain \\(T\\).
- Remove \\(\neg T\\) from clauses (6) and (7).

The resulting clause set is:

\\[ S_3= \left\\{ \begin{array}{ll} (4)&\\{\neg R,S\\}\\\ (6)&\\{\neg R\\}\\\ (7)&\\{R\\} \end{array} \right\\} \\]

We now have the unit clause \\(\\{\neg R\\}\\).

Propagating \\(\neg R\\):

- Remove clauses (4) and (6), because they contain \\(\neg R\\).
- Remove \\(R\\) from clause (7).

This produces:

\\[ S_4=\\{\square\\} \\]

First branch: unsatisfiable

Since we obtained the empty clause, the branch \\(Q=\text{false}\\) is unsatisfiable.

**4. Second branch:&#x20;**\\(Q=\text{true}\\)

We start with:

\\[ S\_{1,1}= \left\\{ \begin{array}{ll} (1)&\\{Q,T\\}\\\ (3)&\\{\neg Q,R\\}\\\ (4)&\\{\neg R,S\\}\\\ (5)&\\{\neg R,\neg S,T\\}\\\ (6)&\\{\neg R,\neg T\\}\\\ (7)&\\{R,\neg T\\}\\\ (8)&\\{Q\\} \end{array} \right\\} \\]

We have the unit clause \\(\\{Q\\}\\).

Applying unit propagation:

- Remove clause (1), because it contains \\(Q\\).
- Remove \\(\neg Q\\) from clause (3).

We obtain:

\\[ S_2'= \left\\{ \begin{array}{ll} (3)&\\{R\\}\\\ (4)&\\{\neg R,S\\}\\\ (5)&\\{\neg R,\neg S,T\\}\\\ (6)&\\{\neg R,\neg T\\}\\\ (7)&\\{R,\neg T\\} \end{array} \right\\} \\]

Now we have the unit clause \\(\\{R\\}\\).

Propagating \\(R\\):

- Remove clauses (3) and (7), because they contain \\(R\\).
- Remove \\(\neg R\\) from clauses (4), (5), and (6).

We obtain:

\\[ S_3'= \left\\{ \begin{array}{ll} (4)&\\{S\\}\\\ (5)&\\{\neg S,T\\}\\\ (6)&\\{\neg T\\} \end{array} \right\\} \\]

We now have the unit clause \\(\\{S\\}\\).

Propagating \\(S\\):

- Remove clause (4), because it contains \\(S\\).
- Remove \\(\neg S\\) from clause (5).

The resulting clause set is:

\\[ S_4'= \left\\{ \begin{array}{ll} (5)&\\{T\\}\\\ (6)&\\{\neg T\\} \end{array} \right\\} \\]

We now have two contradictory unit clauses:

\\[ \\{T\\},\qquad \\{\neg T\\} \\]

Propagating either one produces the empty clause:

\\[ S_5'=\\{\square\\} \\]

Second branch: unsatisfiable

Therefore, the branch \\(Q=\text{true}\\) is also unsatisfiable.

**5. Conclusion**

According to the DPLL algorithm, when there are no unit clauses, we branch on an arbitrary atom and investigate both possible assignments.

We have shown:

\\[ \begin{aligned} DPLL(S\_{1,0}) &= \text{false}\\\ DPLL(S\_{1,1}) &= \text{false} \end{aligned} \\]

Therefore:

\\[ \begin{aligned} DPLL(S) &=DPLL(S\_{1,0})\lor DPLL(S\_{1,1})\\\ &=\text{false}\lor\text{false}\\\ &=\text{false} \end{aligned} \\]

Hence, both branches lead to a contradiction, and we conclude:

\\[ \boxed{S\text{ is unsatisfiable.}} \\]

{{< /details >}}


### Exercise 7 (Unifier)

(a) Find the most general unifier of \(F = f(x, z, z)\) and \(G = f(g(a,y), h(v), h(v))\).

(b) Why can we not find a general unifier for \(F = g(x,y)\) and \(G = g(f(y), f(x))\)?


{{< details "Solution a)" "false" >}}

$$
F = f(g(a,y),z,z)
$$
$$
G = f(g(a,y), h(v), h(v))
$$

$$
F = f(g(a,y),h(v),h(v))
$$
$$
G = f(g(a,y), h(v), h(v))
$$

$$
F = f(g(a,y),h(y),h(y))
$$
$$
G = f(g(a,y), h(y), h(y))
$$

$$
\phi_1 = id
$$
$$
\phi_2 = \{x/g(a,y)\} \circ id
$$
$$
\phi_3 = \{z/h(v)\} \circ \{x/g(a,y)\} \circ id = \{z/h(v), x/g(a,y)\}
$$
$$
\mu = \phi_4 = \{v/y\} \circ \{z/h(v), x/g(a,y)\} = \{v/y, z/h(v), x/g(a,y)\}
$$

{{< /details >}}

{{< details "Solution b)" "false" >}}

$$
F = g(x,y)
$$
$$
G = g(f(y), f(x))
$$

$$
F = g(f(y), y)
$$
$$
G = g(f(y), f(f(y)))
$$

$$
\phi_1 = id
$$
$$
\phi_2 = \{x/f(y)\} \circ id
$$

{{< /details >}}



### Exercise 8 (Hilbert Calculus)

We consider the propositional Hilbert calculus introduced in the lecture.

Show, by giving an explicit derivation using Ax1, Ax3, and Modus Ponens, that:

\\[ \\{A,\neg A\\}\vdash\_{H_0} B. \\]

Briefly explain the meaning of this statement.


{{< details "Solution" "false" >}}
We want to show:

\\[ \\{A,\neg A\\}\vdash\_{H_0} B \\]

We instantiate Ax1 and Ax3 as follows:

| Line | Formula                                                    | Justification                             |
| ---- | ---------------------------------------------------------- | ----------------------------------------- |
| 1    | \\(A\\)                                                    | Assumption                                |
| 2    | \\(\neg A\\)                                               | Assumption                                |
| 3    | \\(\neg A\rightarrow(\neg B\rightarrow\neg A)\\)           | Ax1, \\(\alpha:=\neg A,\ \beta:=\neg B\\) |
| 4    | \\(\neg B\rightarrow\neg A\\)                              | MP, (2), (3)                              |
| 5    | \\((\neg B\rightarrow\neg A)\rightarrow(A\rightarrow B)\\) | Ax3, \\(\alpha:=B,\ \beta:=A\\)           |
| 6    | \\(A\rightarrow B\\)                                       | MP, (4), (5)                              |
| 7    | \\(B\\)                                                    | MP, (1), (6)                              |

Therefore:

\\[ \boxed{\\{A,\neg A\\}\vdash\_{H_0}B} \\]

**Meaning of the statement**
The statement means that **from a contradiction, any formula whatsoever can be derived**. 

{{< /details >}}



### Exercise 9 (Interpolant)

For each of the following pairs of propositional formulas \\(A\\) and \\(B\\), determine an interpolant \\(C\\) using the construction method of Craig's Interpolation Lemma.

**(a)**

\\[ A = P_1 \land P_2 \\]

\\[ B = P_1 \lor P_3 \\]

**(b)**

\\[ A = P_1 \land P_2 \land P_3 \\]

\\[ B = P_1 \lor P_4 \\]


{{< details "Solution a)" "false" >}}

**Step 1: Identify the atoms to eliminate**

The atom \\(P_2\\) occurs in \\(A\\), but not in \\(B\\).

**Step 2: Consider all possible truth assignments**

\\[ A[1] = P_1 \land 1 \equiv P_1 \\]

\\[ A[0] = P_1 \land 0 \equiv 0 \\]

**Step 3: Construct the interpolant**

Disjoin all resulting formulas:

\\[ \begin{aligned} C &\equiv A[1] \lor A[0]\\\ &\equiv P_1 \lor 0\\\ &\equiv P_1 \end{aligned} \\]

Thus, an interpolant is:

\\[ \boxed{C=P_1} \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

**Step 1: Identify the atoms to eliminate**

The atoms \\(P_2\\) and \\(P_3\\) occur in \\(A\\), but not in \\(B\\).

**Step 2: Consider all possible truth assignments**

Since we eliminate two atoms, there are \\(2^2=4\\) possible assignments.

\\[ A[1,1] = P_1 \land 1 \land 1 \equiv P_1 \\]

\\[ A[1,0] = P_1 \land 1 \land 0 \equiv 0 \\]

\\[ A[0,1] = P_1 \land 0 \land 1 \equiv 0 \\]

\\[ A[0,0] = P_1 \land 0 \land 0 \equiv 0 \\]

**Step 3: Construct the interpolant**

Disjoin all resulting formulas:

\\[ \begin{aligned} C \equiv{}& A[1,1] \lor A[1,0]\\\ &\lor A[0,1] \lor A[0,0]\\\ \equiv{}& P_1 \lor 0 \lor 0 \lor 0\\\ \equiv{}& P_1 \end{aligned} \\]

Thus, an interpolant is:

\\[ \boxed{C=P_1} \\]

{{< /details >}}


### Exercise 10 (Shannon-Graph)

Given the following Shannon graph, reduce it

{{< img src="/attachments/formsys/task_10_1.png" width="70%" >}}

{{< details "Solution" "false" >}}

{{< img src="/attachments/formsys/task_10_2.png" width="70%" >}}
{{< img src="/attachments/formsys/task_10_3.png" width="70%" >}}
{{< img src="/attachments/formsys/task_10_4.png" width="70%" >}}
{{< img src="/attachments/formsys/task_10_5.png" width="70%" >}}

{{< /details >}}


### Exercise 11 (Horn Formula)

Rewrite the following formula using implications and determine whether it is a Horn formula or not.

$$
\neg P
\land (Q \lor \neg R \lor \neg S)
\land (\neg Q \lor \neg S)
\land R
\land S
\land (\neg Q \lor P)
$$



{{< details "Solution" "false" >}}

It is a Horn formula because we always have at most one positive literal 

$$
(P \rightarrow 0)
\land (R \land S \rightarrow Q)
\land (Q \land S \rightarrow 0)
\land R
\land S
\land (Q \rightarrow P)
$$

{{< /details >}}


### Exercise 12 (Free and Bound Variables)

Mark which variables are bound and which are free

$$
\forall x (p_0(x, y) \rightarrow \forall z (\exists y \, p_1(y, z) \lor \forall x \, p_2(f(x), x)))
$$


{{< details "Solution" "false" >}}

Red is bound, blue is free.

$$
\forall \textcolor{red}{x} \, (p_0(\textcolor{red}{x}, \textcolor{blue}{y}) \rightarrow
\forall \textcolor{red}{z} \, (\exists \textcolor{red}{y} \, p_1(\textcolor{red}{y}, \textcolor{red}{z}) \lor
\forall \textcolor{red}{x} \, p_2(f(\textcolor{red}{x}), \textcolor{red}{x})))
$$

{{< /details >}}


### Exercise 13 (Substitutions)

Given the following substitutions, determine the resulting expression after applying each substitution.

1.
$$
\sigma = \{x/f(x,y), y/g(x)\}
$$

$$
\sigma(f(x,y)) = ; ?
$$

2.
$$
\mu = \{x/c, y/d\}
$$

$$
\mu(\exists y,p(x,y)) = ; ?
$$

3.
$$
\sigma_1 = \{x/f(x,x)\}
$$

$$
\sigma_1(\forall y,p(x,y)) = ; ?
$$

4.
$$
\mu_1 = \{x/y\}
$$

$$
\mu_1(\forall y,p(x,y)) = ; ?
$$


{{< details "Solution" "false" >}}

1.
$$
f(f(x,y),g(x))
$$

2.
$$
\exists y,p(c,y)
$$

3.
$$
\forall y,p(f(x,x),y)
$$

4.
$$
\forall y,p(y,y)
$$

{{< /details >}}


### Exercise 14 (Substitution)

Apply the substitution 

$$
\mu = \{x/a,\ y/v,\ z/g(a,a),\ w/b\}
$$

to 

$$
A = \{f(g(a,x),g(y,b)),\ f(z,g(v,w)),\ f(g(x,a),g(v,b))\}
$$

What do we call \(\mu\)? 


{{< details "Solution" "false" >}}

$$
\begin{aligned}
&f(g(a,a),g(v,b)),\\
&f(g(a,a),g(v,b)),\\
&f(g(a,a),g(v,b))
\end{aligned}
$$

\(\mu\) is a unificator of \(A\).

{{< /details >}}


### Exercise 15 (Robinson's Unification Algorithm)

Determine whether the following set of terms is unifiable using Robinson's unification algorithm. If it is, compute a most general unifier (MGU).

a)
\\[ T= \left\\{ \begin{aligned} &f(g(a,x),g(y,b)),\\\ &f(z,g(v,w)),\\\ &f(g(x,a),g(v,b)) \end{aligned} \right\\} \\]

b)

\\[ T= \left\\{ \begin{aligned} &f(g(x,a),h(y,x)),\\\ &f(g(b,z),h(c,z)),\\\ &f(g(b,a),h(c,a)) \end{aligned} \right\\} \\]


{{< details "Solution a)" "false" >}}

**Step 1: Compute the difference&#x20;**\\(D(T)\\)**.**

The terms first differ at position \\(2\\). Thus,

\\[ D(T)=\\{g(a,x),z,g(x,a)\\} \\]

**Step 2: Apply a substitution.**

Since \\(z\\) is a variable, we substitute:

\\[ \sigma_1=\\{z\mapsto g(a,x)\\} \\]

Applying \\(\sigma_1\\) yields:

\\[ T_1= \left\\{ \begin{aligned} &f(g(a,x),g(y,b)),\\\ &f(g(a,x),g(v,w)),\\\ &f(g(x,a),g(v,b)) \end{aligned} \right\\} \\]

**Step 3: Compute&#x20;**\\(D(T_1)\\)**.**

The first difference is at position \\(3\\):

\\[ D(T_1)=\\{a,x\\} \\]

Therefore, we choose:

\\[ \sigma_2=\\{x\mapsto a\\} \\]

Applying \\(\sigma_2\\) gives:

\\[ T_2= \left\\{ \begin{aligned} &f(g(a,a),g(y,b)),\\\ &f(g(a,a),g(v,w)),\\\ &f(g(a,a),g(v,b)) \end{aligned} \right\\} \\]

**Step 4: Compute&#x20;**\\(D(T_2)\\)**.**

The terms differ at position \\(6\\):

\\[ D(T_2)=\\{y,v\\} \\]

We substitute:

\\[ \sigma_3=\\{y\mapsto v\\} \\]

After applying \\(\sigma_3\\):

\\[ T_3= \left\\{ \begin{aligned} &f(g(a,a),g(v,b)),\\\ &f(g(a,a),g(v,w)),\\\ &f(g(a,a),g(v,b)) \end{aligned} \right\\} \\]

**Step 5: Compute&#x20;**\\(D(T_3)\\)**.**

The terms differ at position \\(7\\):

\\[ D(T_3)=\\{b,w\\} \\]

We substitute:

\\[ \sigma_4=\\{w\mapsto b\\} \\]

This results in:

\\[ T_4=\\{f(g(a,a),g(v,b))\\} \\]

Since \\(|T_4|=1\\), the algorithm terminates successfully.

**Result:**

The most general unifier is:

\\[ \boxed{ \sigma= \\{ z\mapsto g(a,a),\ x\mapsto a,\ y\mapsto v,\ w\mapsto b \\} } \\]

The resulting unified term is:

\\[ \boxed{f(g(a,a),g(v,b))} \\]


{{< /details >}}



{{< details "Solution b)" "false" >}}


| Step | Difference \\(D(T_i)\\) | Substitution     |
| ---- | ----------------------- | ---------------- |
| 1    | \\(\\{x,b\\}\\)         | \\(x\mapsto b\\) |
| 2    | \\(\\{a,z\\}\\)         | \\(z\mapsto a\\) |
| 3    | \\(\\{y,c\\}\\)         | \\(y\mapsto c\\) |
| 4    | \\(\\{b,a\\}\\)         | \\(a\mapsto b\\) |

**Final substitution**

\\[ \boxed{ \sigma= \\{ x\mapsto b,\\; z\mapsto b,\\; y\mapsto c,\\; a\mapsto b \\} } \\]

**The terms are unifiable.**

After composing the substitutions, all three terms become:

\\[ \boxed{f(g(b,b),h(c,b))} \\]

{{< /details >}}


### Exercise 16 (Normal form)

Transform the formula first into prenex normal form and then into Skolem normal form (with the matrix in conjunctive normal form).

\\[ 
\forall w \left[ (\forall x\\, p(w,x)) \rightarrow (\forall y\\, q(w,y) \land (\exists z\\, r(y,z))) \right] 
\\]

a) Prenex normal form

b) Skolem normal form



{{< details "Solution a)" "false" >}}

We first want to eliminate the implication 

\\[ 
\forall w \left[ \neg (\forall x\\, p(w,x)) \lor (\forall y\\, q(w,y) \land (\exists z\\, r(y,z))) \right] 
\\]

Move negation inward

\\[ 
\forall w \left[\exists x\\, \neg p(w,x) \lor (\forall y\\, q(w,y) \land (\exists z\\, r(y,z))) \right] 
\\]

Move quantifier out


\\[ 
\forall w \exists x\\,\forall y\\,\exists z\\,\left[\neg p(w,x) \lor (q(w,y) \land (r(y,z))) \right] 
\\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

Distributing OR and AND

\\[
\forall w \exists x\\,\forall y\\,\exists z\\,\left[(\neg p(w,x) \lor q(w,y)) \land (\neg p(w,x) \lor (r(y,z))) \right] 
\\]

Replacing exist quantors

\\[
\forall w,\forall y\\,\left[(\neg p(w,f_1(w)) \lor q(w,y)) \land (\neg p(w,f_1(w)) \lor (r(y,f_2(w, y)))) \right] 
\\]

{{< /details >}}


### Exercise 17 (Translate to Predicate Logic)

Given the predicate-logic signature \\(\Sigma\\). It contains the unary predicate symbols \\(hund\\) and \\(katze\\), the unary function symbol \\(mutter\\), and the constant \\(bello\\).

For evaluating the formulas, only interpretations over \\(\Sigma\\) are considered in which:

- The universe \\(D\\) is the set of all animals.
- \\(hund(x)\\) is true if and only if \\(x\\) is a dog.
- \\(katze(x)\\) is true if and only if \\(x\\) is a cat.
- \\(mutter(x)\\) denotes the mother of \\(x\\).
- \\(bello\\) denotes the animal Bello.

Write a formula of predicate logic with equality over&#x20;**\\(\Sigma\\)**&#x20;that expresses each of the following statements:

a) Bello and his mother are dogs.

b) Every animal is either a dog or a cat, but not both.

c) All cats have the same mother.

d) There exists a cat that is the mother of at most two animals.


{{< details "Solution a)" "false" >}}

\\[ hund(bello)\land hund(mutter(bello)) \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

\\[
\forall x ((hund(x) \land \neg katze(x)) \lor (\neg hund(x) \land katze(x)))
\\]

{{< /details >}}

{{< details "Solution c)" "false" >}}

\\[
\forall x \forall y ((katze(x) \land katze(y)) \implies (mutter(x) \doteq mutter(y)))
\\]

{{< /details >}}

{{< details "Solution d)" "false" >}}

\\[ 
\exists x\\; \bigg(katze(x)\land \forall y\forall z\forall u\\; \big[ (mutter(y)=x \land mutter(z)=x \land mutter(u)=x)\\\ \rightarrow (y=z\lor y=u\lor z=u) \big]\bigg)  
\\]

{{< /details >}}



### Exercise 18 (DPLL)

Given the following set of propositional logic clauses:

\\[ \begin{aligned} \\{&A,B,\neg C\\},\\\ \\{&A,B,C\\},\\\ \\{&A,\neg B,\neg D\\},\\\ \\{&A,\neg B,D\\},\\\ \\{&\neg A,C\\},\\\ \\{&\neg A,\neg C,D\\},\\\ \\{&\neg A,\neg C,\neg D\\} \end{aligned} \\]

Show, using the **Davis–Putnam–Logemann–Loveland (DPLL) algorithm**, that the set is unsatisfiable.

Provide all intermediate steps. Perform case distinctions on variables in the given order \(A,B,C,D\).

If applicable, indicate your initial case distinctions in the top row.


{{< details "Solution" "false" >}}

| Clause                           | \\(A=T\\)                 | \\(C=T\\)          | \\(A=F\\)                 | \\(B=T\\) | \\(D=T\\)          | \\(B=F\\)          | \\(C=T\\)          |
| -------------------------------- | ------------------------- | ------------------ | ------------------------- | --------- | ------------------ | ------------------ | ------------------ |
| \\(\\{A,B,\neg C\\}\\)           |                           |                    | \\(\\{B,\neg C\\}\\)      |           |                    | \\(\\{\neg C\\}\\) | \\(\\{\neg C\\}\\) |
| \\(\\{A,B,C\\}\\)                |                           |                    | \\(\\{B,C\\}\\)           |           |                    | \\(\\{C\\}\\)      |                    |
| \\(\\{A,\neg B,\neg D\\}\\)      |                           |                    | \\(\\{\neg B,\neg D\\}\\) |           | \\(\\{\neg D\\}\\) |                    |                    |
| \\(\\{A,\neg B,D\\}\\)           |                           |                    | \\(\\{\neg B,D\\}\\)      |           | \\(\\{D\\}\\)      |                    |                    |
| \\(\\{\neg A,C\\}\\)             | \\(\\{C\\}\\)             |                    |                           |           |                    |                    |                    |
| \\(\\{\neg A,\neg C,D\\}\\)      | \\(\\{\neg C,D\\}\\)      | \\(\\{D\\}\\)      |                           |           |                    |                    |                    |
| \\(\\{\neg A,\neg C,\neg D\\}\\) | \\(\\{\neg C,\neg D\\}\\) | \\(\\{\neg D\\}\\) |                           |           |                    |                    |                    |

Not possible to solve.

{{< /details >}}



### Exercise 19 (Propositional logic)

The Linux distribution openSUSE uses a SAT solver for package management. Formalize the following scenario using propositional logic. Use the *italicized terms* as propositional variables.

1. The user wants to install the mail client *mutt*.
2. The mail client requires an *SMTP daemon*.
3. A valid SMTP daemon is either *sendmail*, *postfix*, or *exim*. Exactly one of them may be installed at the same time.
4. *sendmail* makes the installed legacy package *sendmail-tls* obsolete, but that package must not be uninstalled.

Can the package manager fulfil the user's wishes? Justify your answer using the propositional logic model.



{{< details "Solution" "false" >}}

Formula:

\\[ \begin{aligned} \Phi ={}& m \\\ &\land (m \rightarrow (s \lor p \lor e))\\\ &\land (s \lor p \lor e)\\\ &\land (\neg s \lor \neg p)\\\ &\land (\neg s \lor \neg e)\\\ &\land (\neg p \lor \neg e)\\\ &\land (s \rightarrow \neg t)\\\ &\land t \end{aligned} \\]

The formula is satisfiable.

\[
m=1,\quad s=0,\quad p=1,\quad e=0,\quad t=1
\]


{{< /details >}}



### Exercise 20 (Predicate logic)

For each of the following formulas, state whether it is **satisfiable, universally valid, unsatisfiable, or not a formula of first-order predicate logic**. Justify your decisions.

\- (a) \\(\varphi_a = \exists x \neg(\forall x(f(x) \doteq f(x)))\\)

\- (b) \\(\varphi_b = \forall x(f(x) \doteq c) \rightarrow f(f(f(c))) \doteq c\\)

\- (c) \\(\varphi_c = \forall x(\forall y(p(x) \lor \neg p(y)))\\)

\- (d) \\(\varphi_d = \forall x(p(x) \doteq 1 \land p(x) \doteq q(x)) \rightarrow q(x) \doteq 1\\)

\- (e) \\(\varphi_e = ((r \rightarrow s) \rightarrow r) \rightarrow (r \rightarrow (s \rightarrow r))\\)

**Remark:** \\(p, q, r, s\\) are predicate symbols, \\(f\\) is a (unary) function symbol, \\(c\\) is a constant symbol, and \\(x, y\\) are variables. A formula may have more than one of the listed properties.



{{< details "Solution a)" "false" >}}

1. \\(f(x) \doteq f(x)\\) is always true, because everything is equal to itself.
2. Therefore, \\(\forall x(f(x) \doteq f(x))\\) is always true, and its negation is always false.

The outer existential quantifier cannot change that.

Unsatisfiable

{{< /details >}}


{{< details "Solution b)" "false" >}}

Two possibilities:
- \(f(x) \doteq c\) is false, then from false follows everything i.e. true 
- \(f(x) \doteq c\) is true, then \(f(f(f(c))) \doteq c\) is true.

So its universal.

{{< /details >}}


{{< details "Solution c)" "false" >}}

**Is it satisfiable?**

Construct an interpretation. Choose:

\\[ D=\\{1,2\\} \\]

And let \\(p\\) be true for both elements:

\\[ p(1)=TRUE,\quad p(2)=TRUE \\]

Then \\(p(x)\\) is always true, so the OR is always true.

Therefore, the formula is satisfiable.

**Is it universally valid?**

To be universally valid, the formula must hold for every possible interpretation.

Try this interpretation:

\\[ D=\\{1,2\\} \\]

\\[ p(1)=TRUE,\quad p(2)=FALSE \\]

Choose \\(x=2\\) and \\(y=1\\):

\\[ p(2)\lor \neg p(1) \\]

\\[ FALSE\lor FALSE=FALSE \\]

Thus, the formula is false under this interpretation.

{{< /details >}}


{{< details "Solution d)" "false" >}}

The equality takes in terms, which is violated here i.e. we compare a predicate which gives us a truth value with a constant that has no truth value.

So this is not a valid formula.

{{< /details >}}


{{< details "Solution e)" "false" >}}

Predicates need arguments, which is missing here.

So this is not a valid formula.

{{< /details >}}


### Exercise 21 (Translating to Predicate Logic)

In this exercise, statements about family relationships are to be formalized using first-order predicate logic.

The signature \\(\Sigma\_{\text{family}}\\) contains the two binary predicates `mother` and `father`. Formulas are evaluated in interpretations whose universe is a set of people.

Here, `mother(a, b)` (or `father(a, b)`) means that \\(a\\) is the mother (or father) of \\(b\\).

a) "Every person has exactly one mother."

b) "Nobody can be a parent of their own parents."

c) "Scrooge is the uncle of Donald."

For this purpose, let `Donald` and `Scrooge` be two constant symbols in \\(\Sigma\_{\text{family}}\\).

**Hint:** An uncle is a brother of one of someone's parents. You may define a suitable ternary predicate with respect to the semantics of `mother` and `father`, or encode the statement using `mother` and `father`.


{{< details "Solution a)" "false" >}}

\\[ \forall a\exists b,c\\; mother(b,a)\land ((mother(b,a)\land mother(c,a))\rightarrow b=c) \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

\\[ \forall a\forall b\\; ((mother(a,b)\lor father(a,b)) \rightarrow \neg(mother(b,a)\lor father(b,a))) \\]

{{< /details >}}


{{< details "Solution c)" "false" >}}

\\[ \exists x\exists y\\; \big( (mother(x,\text{Donald})\lor father(x,\text{Donald})) \land brother(\text{Dagobert},x) \big) \\]

With

\\[ \boxed{ \begin{aligned} sibling(x,y)\iff \exists z\\;(& (mother(z,x)\land mother(z,y))\\\ &\lor (father(z,x)\land father(z,y)) ) \end{aligned} } \\]

This means that \\(x\\) and \\(y\\) share at least one mother or father.

\\[ \boxed{brother(x,y)\iff male(x)\land sibling(x,y)} \\]

{{< /details >}}



### Exercise 22 (Translating to Predicate Logic)

Formalize the following statements in first-order predicate logic with equality. Use the interpreted symbols specified for each statement.

a) Dogs that bark do not bite.

Predicates: `dog(·)`, `barks(·)`, `bites(·)`.

b) Not everything that glitters is gold.

Predicates: `gold(·)`, `glitters(·)`.

c) Attack is the best defense.

Constant: `attack`

Predicates: `is_defence(·)`, `better(·, ·)`.

You may assume that the interpretation of `better(·, ·)` is reflexive.

d) The statement "Everything has an end" is ambiguous. The word "an" can mean, for example, "at least one", "exactly one", or "one and the same".

One possible formalization of the statement is:

\\[ \exists e.\forall x.\ end\\\_of(e,x) \\]

Give two further formalizations of "Everything has an end" such that all three formalizations are semantically distinct.

Use the predicate symbol `end_of(·, ·)`.



{{< details "Solution a)" "false" >}}

\\[ \forall x\\;((dog(x)\land barks(x))\rightarrow\neg bites(x)) \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

\\[ \neg\forall x\\,(glitters(x)\rightarrow gold(x)) \\]

{{< /details >}}


{{< details "Solution c)" "false" >}}

\\[ is\\\_defence(attack)\land \forall x\\;(is\\\_defence(x)\rightarrow better(attack,x)) \\]

{{< /details >}}


{{< details "Solution d)" "false" >}}


**1. At least one end**


\\[ \boxed{\forall x\exists y\\;end\\\_of(x,y)} \\]

**2. Exactly one end**


\\[ \boxed{ \forall x\exists y\big( end\\\_of(x,y)\land \forall z(end\\\_of(x,z)\rightarrow z=y) \big) } \\]

**3. One and the same end**


\\[ \boxed{\exists y\forall x\\;end\\\_of(x,y)} \\]

{{< /details >}}


### Exercise 23 (Skolem normal form)

Calculate the prenex normal form for the predicate logic formulas (a) and (b) first, and then the Skolem normal form (with the matrix in conjunctive normal form).

**(a)**

\\[ (\forall x\ p(x) \rightarrow \forall x\ q(x)) \rightarrow \forall x\ (p(x) \rightarrow q(x)) \\]

**(b)**

\\[ \exists x\ \forall y\ p(x,y) \lor \exists z\ (p(x,z) \land \forall x\ p(z,x)) \\]

**(c)**

Give a Skolem normal form for (a) that differs from your solution to (a) by more than just variable renaming and equivalence transformations.

{{< details "Solution a)" "false" >}}

Give each quantifier its own variable to avoid clashes:

\\[ (\forall x\\,p(x)\rightarrow\forall y\\,q(y)) \rightarrow \forall z\\,(p(z)\rightarrow q(z)) \\]

Using \\(A\rightarrow B\equiv\neg A\lor B\\):

\\[ \neg(\neg\forall x\\,p(x)\lor\forall y\\,q(y)) \lor \forall z\\,(\neg p(z)\lor q(z)) \\]

Apply De Morgan's laws:

\\[ (\forall x\\,p(x)\land\neg\forall y\\,q(y)) \lor \forall z\\,(\neg p(z)\lor q(z)) \\]

Apply quantifier negation:

\\[ (\forall x\\,p(x)\land\exists y\\,\neg q(y)) \lor \forall z\\,(\neg p(z)\lor q(z)) \\]

Distribute \\(\lor\\) over \\(\land\\):

\\[ (\forall x\\,p(x)\lor\forall z\\,(\neg p(z)\lor q(z))) \land (\exists y\\,\neg q(y)\lor\forall z\\,(\neg p(z)\lor q(z))) \\]

Move all quantifiers to the front, renaming variables if necessary:

\\[ \forall x\\,\exists y\\,\forall z\\, \left[ (p(x)\lor\neg p(z)\lor q(z)) \land (\neg q(y)\lor\neg p(z)\lor q(z)) \right] \\]

This is the **prenex normal form**, with the matrix already in CNF.

The existential variable \\(y\\) is preceded by the universal variable \\(x\\). Therefore, replace \\(y\\) with a Skolem function \\(f(x)\\):

\\[ \forall x\\,\forall z\\, \left[ (p(x)\lor\neg p(z)\lor q(z)) \land (\neg q(f(x))\lor\neg p(z)\lor q(z)) \right] \\]

{{< /details >}}


{{< details "Solution b)" "false" >}}

**1. Original formula**

\\[ \exists x\forall y\\,p(x,y) \lor \exists z\\,(p(x,z)\land\forall x\\,p(z,x)) \\]

**2. Rename bound variables**

\\[ \exists x\forall y\\,p(x,y) \lor \exists z\\,(p(x,z)\land\forall w\\,p(z,w)) \\]

**3. Distribute OR over AND (CNF)**

\\[ \begin{aligned} (&\exists x\forall y\\,p(x,y)\lor\exists z\\,p(x,z))\\\ &\land(\exists x\forall y\\,p(x,y)\lor\exists z\forall w\\,p(z,w)) \end{aligned} \\]

**4. Rename variables and move quantifiers to the front (PNF)**

\\[ \begin{aligned} \exists a\forall b\exists c\exists d\forall e\exists f\forall g\quad [ &(p(a,b)\lor p(x,c))\\\ &\land(p(d,e)\lor p(f,g))] \end{aligned} \\]

**5. Skolemization**

| Variable | Replacement    |
| -------- | -------------- |
| \\(a\\)  | \\(c_1\\)      |
| \\(c\\)  | \\(f_1(b)\\)   |
| \\(d\\)  | \\(f_2(b)\\)   |
| \\(f\\)  | \\(f_3(b,e)\\) |

**6. Final Skolem normal form**

\\[ \boxed{ \begin{aligned} &(p(c_1,b)\lor p(x,f_1(b)))\\\ &\land(p(f_2(b),e)\lor p(f_3(b,e),g)) \end{aligned} } \\]

Universal quantifiers are omitted by convention. The original free \\(x\\) remains free.

{{< /details >}}


{{< details "Solution c)" "false" >}}


Starting from (a):

\\[ (\forall x\\,p(x)\rightarrow\forall y\\,q(y)) \rightarrow\forall z\\,(p(z)\rightarrow q(z)) \\]

After implication elimination and De Morgan:

\\[ (\forall x\\,p(x)\land\exists y\\,\neg q(y)) \lor \forall z\\,(\neg p(z)\lor q(z)) \\]

Distribute and move the quantifiers. One valid alternative prenex form is:

\\[ \exists y\forall x\forall z\\, \left[ (p(x)\lor\neg p(z)\lor q(z)) \land (\neg q(y)\lor\neg p(z)\lor q(z)) \right] \\]

Now Skolemize \\(y\\). Since there are no preceding universal quantifiers, replace it with a constant \\(c\\):

\\[ \boxed{ \begin{aligned} &(p(x)\lor\neg p(z)\lor q(z))\\\ &\land(\neg q(c)\lor\neg p(z)\lor q(z)) \end{aligned} } \\]

This is a different Skolem normal form from the one using \\(f(x)\\).

{{< /details >}}


### Exercise 24 (Satisfiability using markings)

Check the following Horn formulas for satisfiability using the marking algorithm presented in the lecture.

In the satisfiable case, provide a model and indicate the atoms marked by the algorithm.

**(a)**

\\[ (P_1\land P_2\rightarrow P_3) \land(P_1\land P_3\rightarrow P_4) \land P_1 \land(P_2\rightarrow P_4) \land P_3 \\]

**(b)**

\\[ P_5 \land(P_2\land P_4\rightarrow 0) \land(P_5\rightarrow P_1) \land(P_2\land P_5\rightarrow P_4) \land(P_1\rightarrow P_2) \\]


{{< details "Solution a)" "false" >}}

**Initial marking**

Facts (atoms without premises):

- \\(P_1\\)
- \\(P_3\\)

Marked

\\(P_1, P_3\\)



**Apply the rules**

- \\(P_1\land P_2\rightarrow P_3\\): cannot apply, since \\(P_2\\) is unmarked.
- \\(P_1\land P_3\rightarrow P_4\\): both premises are marked, so mark \\(P_4\\).
- \\(P_2\rightarrow P_4\\): cannot apply, since \\(P_2\\) is unmarked.

**Step 3: Fixed point**

No further atoms can be marked.

Satisfiable

The final marked atoms are:

\\[ \boxed{\\{P_1,P_3,P_4\\}} \\]

{{< /details >}}

{{< details "Solution b)" "false" >}}

1. \\(P_5\\) is a fact. Mark \\(P_5\\).
2. \\(P_5\rightarrow P_1\\): mark \\(P_1\\).
3. \\(P_1\rightarrow P_2\\): mark \\(P_2\\).
4. \\(P_2\land P_5\rightarrow P_4\\): mark \\(P_4\\).
5. \\(P_2\land P_4\rightarrow 0\\): both premises are marked, so we derive a contradiction.

Unsatisfiable.

{{< /details >}}


### Exercise 25 (Satisfiability using marking)

The (propositional logic) clause set \\(S\\) consists of:

\\[ \begin{aligned} S = \\{& \\{\neg B,C\\},\\\ &\\{\neg A,B,C\\},\\\ &\\{\neg A,B,\neg C\\},\\\ &\\{\neg B,\neg C\\},\\\ &\\{A,B,C\\},\\\ &\\{A,B,\neg C\\} \\} \end{aligned} \\]

Show, using the **Davis–Putnam–Logemann–Loveland (DPLL) algorithm**, that \\(S\\) is unsatisfiable.

Provide all intermediate steps and perform case distinctions on \\(B\\) (and subsequently, if necessary, on \\(A\\)).


{{< details "Solution" "false" >}}

Initial clause set:

\\[ S=\\{\\{\neg B,C\\},\\{\neg A,B,C\\},\\{\neg A,B,\neg C\\}, \\{\neg B,\neg C\\},\\{A,B,C\\},\\{A,B,\neg C\\}\\} \\]

**Case 1:&#x20;**\\(B=T\\)

Remove clauses 2, 3, 5, 6 and remove \\(\neg B\\) from clauses 1 and 4.

\\[ S_1=\\{\\{C\\},\\{\neg C\\}\\} \\]

Contradiction.

**Case 2:&#x20;**\\(B=F\\)

Remove clauses 1 and 4 and remove \\(B\\) from the remaining clauses.

\\[ S_2=\\{\\{\neg A,C\\},\\{\neg A,\neg C\\},\\{A,C\\},\\{A,\neg C\\}\\} \\]

**Case 2.1:&#x20;**\\(A=T\\)

\\[ S\_{2.1}=\\{\\{C\\},\\{\neg C\\}\\} \\]

Contradiction.

**Case 2.2:&#x20;**\\(A=F\\)

\\[ S\_{2.2}=\\{\\{C\\},\\{\neg C\\}\\} \\]

Contradiction.

**Conclusion**

All branches lead to contradictions.

\\[ \boxed{S\text{ is unsatisfiable.}} \\]

{{< /details >}}
