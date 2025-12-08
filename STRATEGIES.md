# Available Strategies

Strategies are prompting techniques that guide how the AI processes your input. Use them with the `--strategy` flag to enhance results for specific tasks.

## Standard Prompting

**Usage:** `--strategy standard`

Direct, straightforward prompting without additional reasoning steps. Best for simple, well-defined tasks.

## Chain-of-Thought (CoT)

**Usage:** `--strategy cot`

Encourages the AI to show its reasoning process step-by-step. Improves accuracy on complex problems requiring logical reasoning.

**Best for:** Math problems, logical puzzles, multi-step analysis

## Atom-of-Thought (AoT)

**Usage:** `--strategy aot`

Breaks down thinking into atomic, fundamental steps. More granular than CoT for highly complex reasoning.

**Best for:** Complex technical analysis, detailed problem-solving

## Tree-of-Thought (ToT)

**Usage:** `--strategy tot`

Explores multiple reasoning paths simultaneously, like branches of a tree. Helps find optimal solutions.

**Best for:** Creative problem-solving, decision-making with multiple options

## Chain-of-Draft (CoD)

**Usage:** `--strategy cod`

Iteratively drafts and refines the response through multiple passes.

**Best for:** Writing tasks, content creation requiring polish

## Least-to-Most

**Usage:** `--strategy ltm`

Solves problems by starting with the simplest sub-problem and building up to the full solution.

**Best for:** Learning new concepts, breaking down complex topics

## Self-Consistency

**Usage:** `--strategy self-consistent`

Generates multiple reasoning paths and selects the most consistent answer.

**Best for:** Critical decisions, fact-checking, validation

## Self-Refine

**Usage:** `--strategy self-refine`

The AI critiques and improves its own output iteratively.

**Best for:** High-quality content, code review, editing

## Reflexion

**Usage:** `--strategy reflexion`

Reflects on mistakes and adjusts approach based on feedback.

**Best for:** Learning from errors, adaptive problem-solving

---

## Usage Examples

```bash
# Use Chain-of-Thought for analysis
./run_ideafy.sh analyze_paper "Research paper text..." --strategy cot

# Use Self-Refine for writing
./run_ideafy.sh write_essay "Essay topic..." --strategy self-refine

# Standard prompting for simple tasks
./run_ideafy.sh summarize "Article text..." --strategy standard
```
