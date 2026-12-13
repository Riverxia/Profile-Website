---
title: Compilers, but Judgmental
date: 2026-12-07
description: An unnecessarily disrespectful examination of programs that criticize other programs.
tags: compilers, build systems, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful examination of programs that criticize other programs.*

A compiler translates a program from one representation into another.

This apparently straightforward undertaking has resulted in formal language theory, sophisticated graph algorithms, entire research institutions, several competing intermediate representations, and an enormous quantity of software written to determine whether another piece of software is acceptable.

The programmer writes instructions for the computer.

The compiler reads those instructions.

The compiler has concerns.

## I. The Major Judicial Institutions

| Compiler | Description |
|---|---|
| GCC | We have been compiling things since 1987. Your objection has probably been discussed on a mailing list. |
| Clang | Here is your mistake, precisely highlighted, with a suggested correction. |
| MSVC | Your C++ program has entered the Windows administrative ecosystem. |
| ICC | Your numerical computation has been introduced to Intel's performance ambitions. |
| ICX | Intel's performance ambitions have migrated to LLVM. |
| AOCC | AMD would also like your numerical computation to finish. |
| NVCC | Your C++ program has acquired a graphics card and a second compilation trajectory. |
| NVIDIA HPC Compilers | Your scientific computation has been assigned considerably more hardware. |
| rustc | Your program has failed to establish its legal right to exist. |
| GCC Rust | Rust has been invited into another compiler infrastructure. |
| GHC | Your mathematical expression has been subjected to several increasingly abstract transformations. |
| Go compiler | Your program will compile quickly, provided you remove that unused variable. |
| javac | Your organizational hierarchy has been translated into bytecode. |
| Kotlin compiler | Java's complaints have acquired their own compilation pipeline. |
| Roslyn | Your compiler is also an extensible platform for investigating your code. |
| Swift compiler | Your type inference problem has become an endurance event. |
| Zig compiler | Your compiler has been assigned both translation and substantial computational responsibilities. |
| TinyCC | We would like to finish compiling before you notice that compilation occurred. |
| PCC | Your compiler has historical significance. |
| CompCert | We have developed a machine-checked argument that the compiler preserves the relevant semantics. |
| Emscripten | Your native application would like to live inside a browser. |
| SDCC | Your target processor has approximately the computational resources of a household appliance. |
| Keil | Your microcontroller has entered a commercial development ecosystem. |
| IAR | Embedded compilation with institutional procurement arrangements. |
| Free Pascal | Pascal has declined to become a historical footnote. |
| GFortran | Your atmospheric simulation is being compiled. |
| Flang | Your atmospheric simulation is being compiled through LLVM. |
| LFortran | Your atmospheric simulation would like an interactive development experience. |

A compiler is itself a program.

It can contain bugs.

This is a deeply uncomfortable fact for everyone who relies on compilers to identify bugs in programs.

## II. Compiler Infrastructure: Compilers for Compilers

| Infrastructure | Description |
|---|---|
| LLVM | Your language has acquired an intermediate representation and an extensive collection of optimization passes. |
| GCC infrastructure | Your language has entered a mature compiler civilization with substantial historical continuity. |
| MLIR | One intermediate representation was insufficient. We have developed infrastructure for many of them. |
| Cranelift | We would like machine code without spending all afternoon producing it. |
| QBE | Compiler backends do not necessarily require an entire institution. |
| libgccjit | GCC has been invited into your running program. |
| LLVM ORC JIT | Your runtime would like sophisticated compilation services on demand. |
| Binaryen | Your WebAssembly has been subjected to additional reconsideration. |
| SPIR-V | Your shader has acquired a portable intermediate vocabulary. |
| TVM | Your tensor computation has become a compiler optimization problem. |
| XLA | Your numerical operations have been consolidated into an aggressively optimized computational arrangement. |
| Triton | GPU kernels have acquired a higher-level language and performance ambitions. |
| IREE | Your machine-learning computation would like to execute across heterogeneous hardware. |

LLVM is particularly fascinating.

It provides reusable infrastructure for representing, analyzing, transforming, and generating code.

A language designer no longer necessarily needs to implement an entire optimizing backend.

They can instead spend their time explaining their language's semantics to LLVM.

This is progress.

## III. The Compilation Pipeline: Seven Layers of Judgment

| Stage | Description |
|---|---|
| Preprocessing | Your source code has been modified before the compiler formally meets it. |
| Lexical analysis | Your characters have been organized into meaningful pieces. |
| Parsing | Your pieces must satisfy a grammar. |
| Semantic analysis | Grammatically correct. Conceptually questionable. |
| IR generation | Your program has been translated into a representation the compiler prefers. |
| Optimization | Your implementation has been subjected to reconsideration. |
| Code generation | Your abstract computational intentions have been assigned physical instructions. |
| Assembly | The instructions have acquired binary representations. |
| Linking | All the promises made during compilation are now being investigated. |
| Loading | Your executable has been granted accommodation in an address space. |

The programmer considers compilation a single operation.

The compiler toolchain considers this interpretation insufficiently granular.

The build engineer would like to cache each operation separately.

## IV. Lexical Analysis: Your Characters Have Been Classified

| Concept | Description |
|---|---|
| Lexer | Your text has been chopped into administratively meaningful pieces. |
| Token | A piece of text with an assigned grammatical identity. |
| Keyword | This word has been reserved for official use. |
| Identifier | You may name this thing, subject to the applicable restrictions. |
| Literal | The value has been provided directly. |
| Regular expression | A compact description of a potentially extensive set of strings. |
| DFA | We have exactly one applicable transition for each input symbol. |
| NFA | Several possible interpretations may remain active. |
| Maximal munch | Consume the longest valid token. We will discuss your intentions afterward. |
| Lexer state | The meaning of subsequent characters depends on historical circumstances. |
| Unicode normalization | Your visually identical identifiers may require administrative reconciliation. |

### Lexer generators

| Tool | Description |
|---|---|
| Lex | Your token definitions have become a program. |
| Flex | Lex, but we would like the generated program to be fast. |
| re2c | Your regular expressions have acquired highly specialized machine-level ambitions. |
| Logos | Rust would like your token definitions to be declarative. |
| Ragel | Your state machine has acquired code-generation responsibilities. |

The lexer generally does not care what your program means.

It is merely determining whether your text can be divided into acceptable lexical units.

Your program has not yet reached the stage at which it can be conceptually incorrect.

It is currently being evaluated as a collection of characters.

## V. Parsing: Your Grammar Is Under Investigation

| Concept | Description |
|---|---|
| Grammar | A formal description of acceptable grammatical arrangements. |
| Context-free grammar | Each production may be applied without consulting its surrounding grammatical context. |
| Parse tree | Your complete grammatical ancestry. |
| AST | Your grammatical ancestry with unnecessary paperwork removed. |
| Recursive descent | Each grammatical production has acquired a function. |
| LL parsing | We are constructing a leftmost derivation while reading from the left. |
| LR parsing | We are reconstructing a rightmost derivation in reverse while reading from the left. |
| LALR | LR parsing has been placed on a more economical state budget. |
| GLR | Several grammatical interpretations may remain under consideration. |
| Pratt parsing | Operators have acquired binding powers and administrative responsibilities. |
| PEG | Alternatives are evaluated according to an explicit order of preference. |
| Packrat parsing | We have remembered previous parsing decisions to avoid reconsidering them. |
| Earley parsing | Your context-free grammar has acquired a dynamic programming algorithm. |
| CYK | Your grammar has been normalized. Your substring intervals are now a DP problem. |
| Shift-reduce conflict | We cannot decide whether to consume more input or conclude the current grammatical arrangement. |
| Reduce-reduce conflict | Several grammatical arrangements would like to claim responsibility. |
| Left recursion | Your grammatical production has become recursively interested in itself. |
| Error recovery | Your program is incorrect, but we would like to discover how much more incorrect it is. |

### Parser generators

| Tool | Description |
|---|---|
| Yacc | Your grammar has become an LALR parser. |
| Bison | Yacc has acquired additional capabilities and a GNU identity. |
| ANTLR | Your grammar has become a substantial language-processing infrastructure. |
| Tree-sitter | Your editor would like a syntax tree even while your program is actively incorrect. |
| Menhir | OCaml has acquired sophisticated LR parser generation. |
| Lark | Python would like to investigate formal grammars. |
| PLY | Python has recreated the traditional Lex and Yacc experience. |
| LALRPOP | Rust would like your grammar to compile into more Rust. |
| pest | Rust has developed an interest in parsing expression grammars. |
| nom | Parsing has become function composition with error-handling responsibilities. |

### The dangling else

A conditional statement contains another conditional statement.

An `else` appears.

```c
if (a)
    if (b)
        do_this();
else
    do_that();
```

Which conditional statement owns the `else`?

Humanity has developed formal grammatical conventions to resolve this dispute.

The programmer could also have used braces.

## VI. Semantic Analysis: Correctly Written Nonsense

| Concept | Description |
|---|---|
| Symbol table | We have established a registry of things that allegedly exist. |
| Name resolution | Which thing with this name are you referring to? |
| Lexical scope | Your name is meaningful within a particular territory. |
| Shadowing | Another thing has acquired the same name and greater local relevance. |
| Type checking | Your proposed operation must satisfy the applicable type rules. |
| Type inference | We will attempt to determine the rules you intended to satisfy. |
| Unification | These type expressions must be made consistent. |
| Overload resolution | Several functions have applied for the position. |
| Generic instantiation | The abstract implementation has acquired concrete responsibilities. |
| Lifetime analysis | How long will this arrangement remain valid? |
| Borrow checking | Your access privileges are under investigation. |
| Definite assignment | Has this variable actually received a value? |
| Exhaustiveness checking | Have you considered every possible case? |
| Constant evaluation | Your program has requested that the compiler perform some of its work. |
| Semantic lowering | Your sophisticated language feature has been translated into less sophisticated operations. |

The parser has established that your program is grammatically acceptable.

Semantic analysis establishes whether your grammatically acceptable program is meaningful under the language's rules.

This distinction is also applicable to a substantial quantity of enterprise documentation.

## VII. Intermediate Representations: The Program Has Lost Its Personality

| Representation | Description |
|---|---|
| AST | Your program has become a tree. |
| HIR | Your program remains recognizable, but some of the syntactic decoration has been removed. |
| MIR | Your program has acquired more explicit computational structure. |
| Three-address code | Every operation has been placed on a small operand budget. |
| Quadruples | Your operation has become four administrative fields. |
| Bytecode | Your program has been translated for an abstract machine. |
| LLVM IR | Your program has become a philosophical intermediate representation. |
| GIMPLE | GCC has simplified your program into a more administratively manageable form. |
| RTL | GCC has begun discussing the target machine in considerably greater detail. |
| SelectionDAG | Your operations have become a graph of instruction-selection opportunities. |
| Machine IR | The physical processor has entered the conversation. |
| MLIR dialect | Your domain-specific abstractions have been granted their own vocabulary. |
| CPS | The remainder of your computation has become an explicit responsibility. |
| A-normal form | Intermediate computations have been assigned names to make evaluation more explicit. |

A compiler's intermediate representation is designed to make certain analyses and transformations easier.

Unfortunately, the representation that is ideal for one transformation is not necessarily ideal for another.

This has resulted in compilers containing several intermediate representations.

The intermediate representations occasionally require their own intermediate representations.

## VIII. Static Single Assignment: Identity Cannot Be Modified

SSA form requires each SSA variable to have exactly one definition.

Instead of modifying a variable, the compiler introduces a new version.

This makes numerous data-flow relationships explicit.

| Concept | Description |
|---|---|
| SSA value | You have one definition. Please maintain your identity. |
| Basic block | A straight-line sequence of instructions with a common control-flow arrangement. |
| Control-flow graph | Your program's possible execution paths have become graph edges. |
| Phi node | Several possible historical identities have converged. Select the appropriate one. |
| Dominator | You cannot reach that location without passing through me. |
| Immediate dominator | I am your nearest unavoidable administrative superior. |
| Dominance frontier | My authority ends somewhere around here. |
| Postdominator | All relevant terminating paths from you must eventually pass through me. |
| Def-use chain | Here is where the value was established and everyone who subsequently used it. |
| Memory SSA | Memory operations have acquired their own approximate historical records. |

### The SSA transformation

The programmer writes:

```text
x = x + 1
```

The compiler would prefer:

```text
x2 = x1 + 1
```

The programmer considers this an assignment.

The compiler considers it the creation of a new identity.

The [filesystem article](filesystems-but-existential.html) would like to discuss this further.

### Dominator trees

Compiler engineers use dominator trees to reason about unavoidable points in a control-flow graph.

This involves graph algorithms, depth-first search, and sophisticated data-flow relationships.

Competitive programmers have accidentally acquired a relevant skill set.

Unfortunately, the graph is generated by C++ templates.

## IX. Data-Flow Analysis: Where Did This Value Come From?

| Analysis | Description |
|---|---|
| Reaching definitions | Which previous assignments might be responsible for this value? |
| Live-variable analysis | Will anyone care about this value again? |
| Available expressions | Have we already calculated this? |
| Very busy expressions | Will we inevitably calculate this later? |
| Alias analysis | Are these two references secretly referring to the same thing? |
| Points-to analysis | What could this pointer possibly be pointing at? |
| Escape analysis | Is this object leaving its current jurisdiction? |
| Range analysis | How large or small could this value reasonably become? |
| Nullness analysis | Does this reference actually refer to something? |
| Taint analysis | Where did this information originate, and where might it travel? |
| Call graph analysis | Which functions might call which other functions? |
| Abstract interpretation | Execute an approximation of the program in a mathematically convenient universe. |
| Fixed-point iteration | Continue propagating information until everyone stops changing their minds. |
| Widening | We would like the abstract interpretation to finish eventually. |
| Narrowing | The previous approximation was somewhat enthusiastic. Let's refine it. |

Data-flow analysis often involves propagating information through a graph until a fixed point is reached.

A competitive programmer recognizes this as an iterative graph problem.

A compiler engineer recognizes it as a recurring reason to develop a new analysis framework.

## X. Optimization Passes: Your Contribution Was Unnecessary

| Optimization | Description |
|---|---|
| Constant folding | We have performed your arithmetic in advance. |
| Constant propagation | This variable's identity has become sufficiently predictable. |
| Sparse conditional constant propagation | We have combined arithmetic foresight with selective control-flow investigation. |
| Dead code elimination | Your contribution was unnecessary. |
| Dead store elimination | Nobody read the value you wrote. |
| Common subexpression elimination | You calculated this already. |
| Global value numbering | Different expressions have been identified as computationally equivalent. |
| Copy propagation | This intermediary was administratively unnecessary. |
| Function inlining | Your function has been invited directly into its caller. |
| Tail-call optimization | The previous call frame has no remaining responsibilities. |
| Devirtualization | We have established which implementation you were actually going to call. |
| Strength reduction | Your expensive operation has been replaced by a cheaper administrative equivalent. |
| Loop-invariant code motion | This calculation has no business being inside the loop. |
| Loop unrolling | We have exchanged repetition for repetition. |
| Loop fusion | These loops have compatible schedules. |
| Loop fission | These loops would be more productive apart. |
| Loop interchange | Your nested loops have reconsidered their hierarchy. |
| Loop tiling | Your iteration space has been divided into cache-friendly neighborhoods. |
| Loop unswitching | Your conditional has been promoted outside the loop. |
| Vectorization | Several scalar operations have been persuaded to cooperate. |
| Scalar replacement | Your aggregate object has been administratively disassembled. |
| Instruction combining | Several instructions have been consolidated into a more efficient arrangement. |
| Peephole optimization | We have examined a small neighborhood and identified something embarrassing. |
| Partial redundancy elimination | This calculation was unnecessary on some execution paths. We have improved the arrangement. |
| Branch folding | Your control flow has fewer meaningful choices than you thought. |
| Jump threading | We already know where this branch is going. |
| Reassociation | Your expression has been reorganized under the applicable algebraic rules. |
| Function specialization | This particular caller deserves a more tailored implementation. |
| Interprocedural optimization | Your functions are no longer permitted to keep secrets from one another. |

### The optimizer's central proposition

The programmer has described a computation.

The compiler is not necessarily required to execute that computation in the exact manner described.

It is required to preserve the observable behavior specified by the applicable language semantics.

This distinction is the foundation of modern optimizing compilation.

It is also the foundation of several extremely long arguments on Stack Overflow.

## XI. Optimization Levels: Degrees of Intervention

| Flag | Description |
|---|---|
| `-O0` | We will largely refrain from optional reconsideration. |
| `-Og` | We would like reasonable optimization without making debugging unnecessarily philosophical. |
| `-O1` | We have identified some straightforward improvements. |
| `-O2` | We have developed substantial opinions about your implementation. |
| `-O3` | We have developed additional ambitions. |
| `-Os` | Your executable has been placed on a size budget. |
| `-Oz` | The size budget has become more aggressive. |
| `-Ofast` | Certain semantic commitments have become negotiable, where supported. |
| `-march=native` | Your executable has developed a personal relationship with this processor. |
| `-mtune=native` | Your instruction scheduling has developed a personal relationship with this processor. |
| `-flto` | Separate compilation units have been summoned to a joint meeting. |
| `-fprofile-use` | We have observed your historical behavior and will optimize accordingly. |
| `-g` | The executable has acquired a biography. |
| `-s` | The biography has been substantially removed. |

`-O3` does not mean universally faster than `-O2`.

An optimization can increase code size, worsen instruction-cache behavior, alter register pressure, or make a particular workload less efficient.

Optimization is a multi-objective problem involving imperfect information.

The internet will nevertheless rank the flags numerically.

## XII. Undefined Behavior: The Compiler Was Not Obligated to Believe You

The C and C++ standards define the behavior of valid programs through an abstract machine.

When a program invokes undefined behavior, the standard imposes no requirements on that execution.

Optimizers can use the assumption that executions governed by the language's guarantees do not encounter undefined behavior.

| Situation | Compiler's administrative interpretation |
|---|---|
| Signed integer overflow | The relevant arithmetic was supposed to remain representable. |
| Out-of-bounds access | Your pointer has exceeded its authorized territory. |
| Invalid object lifetime | The object you are referring to is not necessarily alive. |
| Certain unsequenced modifications | Your side effects have failed to establish an acceptable ordering. |
| Data race | Your threads have violated the applicable memory model. |
| Invalid aliasing | Your access does not satisfy the relevant type and aliasing rules. |
| Null pointer dereference | Your pointer has failed to identify a valid object. |

### The optimization paradox

The programmer compiles at `-O0`.

The program works.

The programmer compiles at `-O2`.

The program fails.

The programmer concludes that optimization is broken.

The compiler would like to discuss whether the original program had defined behavior.

The debugger would like everyone to stop making assumptions.

### LLVM's additional vocabulary

| IR concept | Description |
|---|---|
| `undef` | This value may take an arbitrary permitted value under the relevant IR semantics. |
| `poison` | An invalid computational condition has been represented as a value that may propagate. |
| `freeze` | We would like a stable, non-poison value selected from the permitted possibilities. |
| `nsw` | Signed overflow is not part of the agreed arrangement. |
| `nuw` | Unsigned wrapping is not part of the agreed arrangement. |
| `inbounds` | This address calculation has accepted additional constraints. |
| `unreachable` | Execution is not supposed to arrive here. |

LLVM IR is not simply portable assembly.

It has its own semantics.

Treating it as portable assembly is an excellent way to discover that those semantics exist.

## XIII. Register Allocation: Graph Coloring with Financial Consequences

Modern processors provide a limited number of registers.

A program may contain an enormous number of temporary values.

The compiler must determine which values can share registers and which values require additional storage.

| Concept | Description |
|---|---|
| Virtual register | The compiler has imagined another register. |
| Physical register | The processor would like to clarify the actual inventory. |
| Live range | The period during which a value remains relevant. |
| Interference graph | These values cannot occupy the same register simultaneously. |
| Graph coloring | Assign registers without violating the interference relationships. |
| Linear scan | We would like register allocation to finish quickly. |
| Register pressure | There are more relevant values than comfortable accommodations. |
| Spill | Your value has been relocated to memory. |
| Reload | Your value has returned from memory. |
| Coalescing | These moves may be unnecessary if the values share an allocation. |
| Rematerialization | We can reconstruct the value instead of retrieving it. |
| Caller-saved register | The caller is responsible for preserving relevant contents. |
| Callee-saved register | The called function has accepted preservation responsibilities. |

Optimal register allocation is related to difficult combinatorial optimization problems.

The compiler therefore uses heuristics.

The competitive programmer would like to know the constraints.

The processor has sixteen general-purpose architectural registers, several restrictions, and an ABI.

Good luck.

## XIV. Instruction Selection: Please Choose from the Available Silicon

| Mechanism | Description |
|---|---|
| Instruction selection | Translate abstract operations into the processor's available vocabulary. |
| Pattern matching | Several IR operations resemble a useful machine instruction. |
| DAG covering | Cover the computation graph using suitable instruction patterns. |
| Legalization | Your operation is not directly supported by this processor. |
| Instruction scheduling | Arrange instructions to accommodate dependencies and hardware resources. |
| Latency | How long until this instruction's result becomes available? |
| Throughput | How frequently can we begin another operation of this kind? |
| Micro-op | The processor has internally reconsidered your architectural instruction. |
| SIMD lowering | Your vector operation must be translated into the available vector instructions. |
| Predication | Execute the relevant operation subject to a condition. |
| Branchless transformation | We have reconsidered whether this control-flow decision needs a branch. |
| Fused multiply-add | Multiplication and addition have entered a joint arrangement. |
| Cost model | We have estimated how expensive these decisions will be. |
| Target lowering | Your portable computational intentions have encountered local hardware regulations. |

An instruction that is optimal on one microarchitecture may be suboptimal on another.

An instruction that is optimal in isolation may be suboptimal in context.

The compiler has developed cost models.

The processor has developed several generations of undocumented complexities.

They are attempting to cooperate.

## XV. Linkers: All Promises Are Now Being Investigated

| Linker | Description |
|---|---|
| GNU ld | Your object files have entered a historically established administrative process. |
| gold | We would like ELF linking to finish more quickly. |
| LLD | LLVM has developed a linker with substantial performance ambitions. |
| mold | Linking should not constitute a meaningful fraction of your afternoon. |
| ld64 | Your Mach-O binaries have entered Apple's linking infrastructure. |
| MSVC LINK | Your Windows binaries have arrived with appropriate object files and libraries. |
| wasm-ld | Your WebAssembly modules have unresolved relationships. |
| wild | The linker has acquired a Rust implementation and considerable performance ambitions. |

### Linking concepts

| Concept | Description |
|---|---|
| Object file | A partially completed executable with outstanding obligations. |
| Symbol | A named computational entity that may require resolution. |
| Undefined symbol | Someone promised this thing would exist. |
| Strong symbol | I am the authoritative definition. |
| Weak symbol | I am available if nobody more authoritative arrives. |
| Relocation | The address was provisional. |
| Static library | A collection of object files waiting to be recruited. |
| Shared library | Your executable has dependencies that will participate at runtime. |
| Symbol visibility | Not everyone needs to know that this thing exists. |
| Name mangling | Your function's type information has become part of its administrative identity. |
| Demangling | We would like the administrative identity to become human-readable again. |
| COMDAT | Several compilation units have independently generated equivalent material. |
| Identical code folding | These functions appear sufficiently identical to share an implementation under the applicable rules. |
| Section garbage collection | These sections have no remaining relevant references. |
| Linker script | The executable's physical and virtual layout has acquired a constitution. |

### The C++ header file

The header declares a function.

The compiler accepts the declaration.

The source file calls the function.

The compiler produces an object file.

The linker attempts to locate the function's definition.

The definition does not exist.

```text
undefined reference
```

The compiler was not lying.

It was operating under a contractual arrangement that someone else failed to fulfill.

## XVI. Link-Time Optimization: The Departments Have Started Communicating

Traditional separate compilation limits how much information a compiler can use across translation-unit boundaries.

Link-time optimization retains additional program representations so that optimization can occur with broader visibility.

| Mechanism | Description |
|---|---|
| Full LTO | All relevant compilation units have been invited into a single comprehensive discussion. |
| ThinLTO | We have distributed summaries so that the comprehensive discussion can be more scalable. |
| Whole-program analysis | We would like to know what the entire program is doing. |
| Cross-module inlining | Your function has been invited into another translation unit. |
| Internalization | This symbol does not actually need public visibility. |
| Summary index | We have prepared concise administrative biographies of the modules. |
| LTO cache | We remember the conclusions of certain previous discussions. |

LTO provides the compiler with opportunities that are unavailable during ordinary separate compilation.

It can also complicate incremental builds, debugging, toolchain compatibility, and the division of computational work.

The compiler has acquired global knowledge.

The build engineer has acquired additional responsibilities.

## XVII. JIT Compilation: We Will Decide While You're Running

| Mechanism | Description |
|---|---|
| Interpreter | Execute the program through another program. |
| Bytecode interpreter | Execute a compact representation through another program. |
| Baseline JIT | Generate machine code quickly. We can improve it later. |
| Optimizing JIT | We have observed enough behavior to justify more elaborate compilation. |
| Tiered compilation | Your code may be promoted through several performance classifications. |
| Hot function | This function has become statistically important. |
| Inline cache | We remember what kind of object usually arrives here. |
| Hidden class | Your dynamic object has acquired an inferred structural identity. |
| Speculative optimization | We believe this assumption will remain valid. |
| Guard | Verify that the assumption remains valid. |
| Deoptimization | The assumption has been violated. Restore a less ambitious execution state. |
| On-stack replacement | Replace the implementation of code that is already executing. |
| Tracing JIT | We have observed a frequently executed path and would like to specialize it. |
| AOT compilation | We would prefer to make these decisions before execution. |

### V8

JavaScript's semantics permit considerable runtime flexibility.

V8 responds by observing runtime behavior, developing specialized implementations, and maintaining mechanisms for abandoning those implementations when their assumptions cease to hold.

Your function has received integers on its previous thousand calls.

It has now received a string.

The optimization department would like a word.

### JVM warm-up

The first execution may be slow.

Subsequent executions may be faster.

Later executions may be faster still.

A benchmark that does not account for warm-up may measure a substantially different workload than intended.

The benchmark author has published a graph.

The comments section has begun.

## XVIII. Profile-Guided Optimization: Surveillance, but Productive

| Technique | Description |
|---|---|
| Instrumentation | We have inserted additional code to observe your program. |
| PGO | We will optimize your program according to its previously observed behavior. |
| Sampling PGO | We would prefer to observe your program without instrumenting everything. |
| AutoFDO | Hardware performance information has acquired compiler responsibilities. |
| BOLT | Your already-linked binary has been subjected to post-link optimization. |
| Branch probability | We have developed statistical expectations about your decisions. |
| Hot/cold splitting | Frequently executed code and rarely executed code have been assigned different accommodations. |
| Function layout optimization | Frequently related functions should probably live near one another. |
| Basic-block layout | Your instruction cache would appreciate a more considerate arrangement. |

The optimizer traditionally reasons about what a program might do.

Profile-guided optimization gives it information about what the program actually did under a training workload.

The quality of the result depends partly on whether the training workload resembles the real workload.

The programmer has profiled the application's startup screen.

The production workload has other plans.

## XIX. GPU Compilers: The Processor Has Become a Crowd

| Technology | Description |
|---|---|
| CUDA | Your computational workload has been distributed across NVIDIA hardware. |
| HIP | Your computational workload would like greater portability across GPU ecosystems. |
| OpenCL | Heterogeneous computing has acquired a standardized vocabulary. |
| SYCL | Heterogeneous computing would like modern C++ abstractions. |
| PTX | Your GPU program has acquired a virtual instruction set. |
| SASS | The NVIDIA GPU has received its actual machine instructions. |
| ptxas | Your virtual GPU instructions have encountered the physical GPU architecture. |
| SPIR-V | Your shader has acquired a portable intermediate representation. |
| GLSL | Your graphics pipeline has acquired a C-like programming language. |
| HLSL | Your graphics pipeline has acquired Microsoft's interpretation of a C-like programming language. |
| WGSL | The browser would like a standardized shader language. |
| DXC | Your HLSL has entered an LLVM-derived compilation pipeline. |
| Slang | Your shaders would like more sophisticated abstractions and portability. |
| Mesa NIR | Your graphics driver has acquired an intermediate representation of its own. |
| ACO | AMD shader compilation has developed an alternative backend with performance ambitions. |
| Triton | Your matrix multiplication has become a specialized compilation problem. |

### GPU optimization concepts

| Concept | Description |
|---|---|
| SIMT | Several threads execute under a coordinated instruction arrangement. |
| Warp divergence | The threads have developed incompatible opinions about control flow. |
| Memory coalescing | Neighboring threads have agreed to access memory considerately. |
| Occupancy | How many active computational groups can we accommodate? |
| Shared memory | The threads have acquired a local communal workspace. |
| Bank conflict | Several participants would like the same administrative resource simultaneously. |
| Register spilling | Your GPU thread has exceeded its personal storage allowance. |
| Tensor cores | Matrix arithmetic has acquired dedicated silicon. |
| Kernel fusion | Several computational stages have agreed to avoid unnecessary trips through memory. |

The GPU programmer has implemented an algorithm with excellent asymptotic complexity.

The GPU would like to discuss memory access patterns.

The GPU is correct.

## XX. Cross-Compilation: Your Program Is Going Abroad

| Concept | Description |
|---|---|
| Build platform | Where the compiler itself is being built. |
| Host platform | Where the resulting compiler or tool will execute. |
| Target platform | Where the generated code is intended to execute. |
| Target triple | Your program's architectural and platform identity has been compressed into a string. |
| Sysroot | Your target platform's libraries and headers have been given local accommodation. |
| Toolchain | The tools required to produce acceptable artifacts for a particular environment. |
| Cross-linker | Your object files are from another architectural jurisdiction. |
| Canadian cross | The compiler is built on one platform, runs on another, and targets a third. |
| QEMU user mode | We would like to execute this foreign binary without booting an entire foreign operating system. |
| Bare-metal target | Your program has arrived without an operating system. |
| Linker script | Your firmware must occupy the correct physical territory. |

### The cross-compilation experience

You have an x86-64 Linux workstation.

You would like to produce an AArch64 executable.

The compiler supports AArch64.

The linker supports AArch64.

The target's C library is missing.

You obtain the target's C library.

The headers belong to a different version.

You resolve the headers.

The dynamic loader path is incorrect.

The executable is technically an AArch64 executable.

This is not yet the same as being a useful AArch64 executable.

**Zig:** Have you considered bringing more of the toolchain with you?

## XXI. Compiler Bootstrapping: Who Compiled the Compiler?

A compiler is a program.

If the compiler is written in the language it compiles, another implementation must initially be available to translate it.

This introduces a fascinating historical dependency.

| Concept | Description |
|---|---|
| Self-hosting | The compiler can compile its own implementation. |
| Bootstrap compiler | The previous generation has been recruited to establish the next generation. |
| Stage 0 | The initial trusted or otherwise available computational ancestor. |
| Stage 1 | The first newly built compiler. |
| Stage 2 | The compiler has compiled itself using the previous stage. |
| Stage 3 | We would like additional evidence of consistency. |
| Bootstrap seed | The small initial artifact from which the toolchain's civilization begins. |
| Reproducible build | Independent builds should produce equivalent artifacts under the defined conditions. |
| Diverse double-compiling | We would like additional evidence concerning the relationship between source and compiler binaries. |

### The compiler bootstrap paradox

To compile the compiler, you need a compiler.

To obtain that compiler, you may need another compiler.

Eventually, the chain reaches an initial implementation, an existing binary, or some sufficiently primitive computational environment.

Every modern software civilization has an ancestry.

Somewhere in that ancestry, someone wrote machine code by hand.

## XXII. Compiler Diagnostics: Institutional Disappointment

| Diagnostic | Translation |
|---|---|
| Expected expression | We were expecting something meaningful here. |
| Expected semicolon | Your previous statement has unresolved affairs. |
| Undeclared identifier | Who? |
| Conflicting declaration | You have provided inconsistent administrative information. |
| Invalid conversion | These types have incompatible expectations. |
| Ambiguous overload | Several applicants are equally suitable. |
| No matching function | None of the applicants satisfy your requirements. |
| Template instantiation depth exceeded | Your compile-time ambitions have exceeded our tolerance. |
| Recursive type | Your type has become interested in its own existence. |
| Lifetime may not live long enough | Your reference has made commitments beyond its authorized duration. |
| Cannot move out of borrowed content | These possessions are not yours to relocate. |
| Unused variable | Why did you introduce this thing? |
| Unreachable statement | Why did you introduce this statement? |
| Control reaches end of non-void function | You promised a result. |
| Internal compiler error | We have encountered a problem on our side of the arrangement. |
| Compiler killed | The operating system has expressed concerns about our resource consumption. |

### Diagnostic philosophies

**GCC:** Here is your error.

**Clang:** Here is your error, its precise location, and a possible correction.

**Rustc:** Here is your error, an explanation, an illustration, a documentation reference, and a proposed restructuring of your affairs.

**GHC:** Here is the type you expected, the type you obtained, and the mathematical consequences of their disagreement.

**C++ template instantiation:** Here is your error, its ancestry, its extended family, and the complete historical record of how we arrived here.

## XXIII. Build Systems: The Compiler Has Acquired Management

A compiler translates source code.

A build system determines which source code should be translated, using which tools, with which inputs, in which order, under which environment, and whether the result has already been produced.

The distinction is important.

Compilers solve language-processing problems.

Build systems solve dependency, scheduling, caching, and reproducibility problems.

The programmer wanted an executable.

| Build system | Description |
|---|---|
| Make | Your build is a dependency graph with historically significant whitespace. |
| GNU Make | Your dependency graph has acquired a surprisingly powerful macro language. |
| Ninja | Give me the graph. Stop discussing the graph. |
| CMake | Your build system generates another build system. |
| Meson | Your build configuration should be readable by human beings. |
| Autotools | We must determine which features of historical Unix civilization exist on this machine. |
| Bazel | Your build has become distributed computational infrastructure. |
| Buck | Your build has become a large-scale dependency graph with institutional backing. |
| Buck2 | We have reconsidered the architecture of the large-scale dependency graph. |
| Pants | Your monorepo would like fine-grained dependency management and caching. |
| Please | Your build system has been given an unusually polite name. |
| Build2 | C++ build and package management would like an integrated ecosystem. |
| xmake | Your build configuration has acquired Lua. |
| SCons | Your build system is Python. |
| Waf | Your build system is also Python, under different administrative arrangements. |
| Tup | Your build graph would like accurate information about filesystem dependencies. |
| Shake | Your build system has acquired functional programming and dynamic dependencies. |
| redo | Your build rules have been reorganized around dependency discovery. |
| MSBuild | XML has acquired responsibility for building your software. |
| Gradle | Your build configuration is sufficiently programmable to become a software project. |
| Maven | Your build has become an XML document with lifecycle obligations. |
| Cargo | Your Rust project has brought a competent integrated toolchain. |
| SwiftPM | Your Swift package has brought a Swift program describing itself. |
| Zig Build | Your build system is written in the language you are building. |
| Nix | Your software build has become an explicitly described derivation. |
| Guix | Your software build has become an explicitly described derivation, but Scheme. |

Build systems exist because compiling everything from scratch every time is wasteful.

Some build systems have become sophisticated enough that building the build system is itself a meaningful undertaking.

## XXIV. Make: The Ancient Dependency Scriptures

| Concept | Description |
|---|---|
| Target | Something we would like to exist. |
| Prerequisite | Something that must exist or be updated first. |
| Recipe | Instructions for bringing the target into existence. |
| Timestamp | We will infer historical relevance from filesystem metadata. |
| `.PHONY` | This target is an administrative concept rather than an ordinary output file. |
| Pattern rule | Several targets share a common method of creation. |
| Implicit rule | We already know how to make certain things. |
| `$@` | The thing we are making. |
| `$<` | The first prerequisite. |
| `$^` | The distinct prerequisites. |
| `$?` | The prerequisites newer than the target. |
| `=` | Evaluate this variable's expansion when required. |
| `:=` | Evaluate this variable's expansion now. |
| `?=` | Establish this variable only if nobody has established it already. |
| `+=` | Your variable has acquired additional contents. |
| Recursive Make | Your build graph has been divided into departments that may not communicate adequately. |
| Jobserver | The departments must coordinate their parallel computational ambitions. |

### The tab

Make recipes traditionally begin with a tab character.

Spaces are not tabs.

Your editor has converted the tab into spaces.

```text
missing separator
```

The build system has rejected your whitespace on constitutional grounds.

Python is observing from a distance.

### Make's fundamental assumption

If a prerequisite is newer than its target, the target may require rebuilding.

This is a remarkably useful approximation.

It becomes less satisfactory when compilation flags, environment variables, compiler versions, undeclared inputs, generated files, or other relevant circumstances change without the appropriate dependency relationships being represented.

Make has not necessarily failed.

You have provided an incomplete account of reality.

## XXV. CMake and Ninja: Management and Labor

CMake is primarily a build-system generator.

Ninja is a build executor designed around relatively simple build descriptions and fast incremental execution.

Their relationship is particularly entertaining.

| CMake concept | Description |
|---|---|
| `CMakeLists.txt` | Your project has acquired an administrative constitution. |
| `add_executable` | We would like an executable to exist. |
| `add_library` | We would like reusable compiled material to exist. |
| `target_link_libraries` | These targets have established a dependency relationship. |
| `PRIVATE` | This arrangement concerns only the current target. |
| `PUBLIC` | This arrangement concerns the current target and its consumers. |
| `INTERFACE` | This arrangement concerns the consumers. |
| Generator expression | Certain configuration decisions have been deferred to a later stage. |
| Toolchain file | Your build has acquired platform-specific regulations. |
| `find_package` | We would like to discover whether another civilization exists on this machine. |
| Imported target | Another civilization has provided a formal representation of itself. |
| CMake cache | We remember your previous configuration decisions. |
| `FetchContent` | The dependency has been invited into the build configuration. |
| `ExternalProject` | The dependency has retained greater administrative independence. |

### Ninja

| Concept | Description |
|---|---|
| Rule | Here is how to perform an operation. |
| Build edge | Here is where the operation applies. |
| Depfile | The compiler has disclosed additional dependency information. |
| Dyndep | Certain graph relationships will be discovered during the build. |
| Pool | These actions must share a limited resource allowance. |
| `restat` | Check whether the output actually changed before propagating unnecessary work. |
| Build log | We remember which commands produced previous outputs. |

CMake would like to discuss the project.

Ninja would like the discussion to conclude.

The programmer changes a compiler flag.

CMake regenerates the graph.

Ninja executes the affected actions.

The arrangement is surprisingly effective.

The configuration language remains a separate matter.

## XXVI. Bazel: Your Build Is Now a Distributed Systems Problem

Bazel treats software builds as structured computations over explicitly declared inputs, outputs, tools, configurations, and dependencies.

Its architecture is designed to support large codebases, reproducibility, incremental builds, caching, and distributed execution.

This is a fundamentally different level of ambition from running a collection of compiler commands.

| Bazel concept | Description |
|---|---|
| `BUILD` file | This directory has declared its computational responsibilities. |
| `BUILD.bazel` | The same declaration, with more explicit branding. |
| Target | A named entity in the build's administrative universe. |
| Label | A target has acquired a fully qualified address. |
| Package | A directory has become a jurisdiction. |
| Repository | Several packages have established a larger administrative identity. |
| Rule | A reusable procedure for transforming declared inputs into build artifacts. |
| Macro | We would prefer not to repeat target declarations. |
| Starlark | Python-like syntax with deliberately restricted computational ambitions. |
| Provider | A target has supplied structured information to its dependents. |
| Aspect | We would like to traverse the dependency graph with additional responsibilities. |
| Configuration | The same target may have different computational identities under different settings. |
| Transition | A dependency must be evaluated under a different configuration. |
| Platform | The relevant hardware and software environment has been formally described. |
| Toolchain resolution | Select the appropriate tools for the declared platform relationships. |
| Execution platform | Where this action will actually execute. |
| Target platform | Where the resulting artifact is intended to operate. |
| Action | A concrete unit of build work with declared inputs and outputs. |
| Action graph | The actual work required to produce the requested artifacts. |
| Sandbox | Your build action has been placed under controlled environmental conditions. |
| Hermeticity | Undeclared environmental influences are not invited. |
| Remote cache | Someone else may have already performed this computation. |
| Remote execution | Someone else may perform this computation now. |
| Bzlmod | External dependency management has acquired a module system. |
| `MODULE.bazel` | Your repository has declared its external module relationships. |
| Repository rule | External material must be obtained or generated under specified arrangements. |
| Runfiles | Your executable has runtime dependencies that require organized accommodation. |

### The three Bazel graphs

**Target graph:** What depends on what, before full configuration-specific analysis?

**Configured target graph:** What depends on what after applying the relevant build configurations?

**Action graph:** What concrete operations must execute to produce the requested artifacts?

You asked to build a binary.

Bazel has constructed three different interpretations of your request.

All three are useful.

### Bazel query languages

| Command | Description |
|---|---|
| `bazel query` | Explain the declared target relationships. |
| `bazel cquery` | Explain the configured target relationships. |
| `bazel aquery` | Explain the actual actions generated by those relationships. |

A normal build system tells you that something was rebuilt.

Bazel can tell you which configured dependency relationship caused a particular action to exist.

Whether you wanted this level of insight before breakfast is a separate matter.

### Skyframe

Skyframe is Bazel's incremental evaluation framework.

It represents computations and their dependencies, retains relevant results, and invalidates affected computations when their dependencies change.

This is an excellent architectural idea.

It also means that the build system has an internal computational graph beneath the build graphs that the user ordinarily discusses.

The graphs have graphs.

### The hermetic build

An action should produce its outputs from its declared inputs, tools, and relevant execution configuration.

It should not depend on a random executable installed on the developer's laptop, an undocumented environment variable, or a file that happens to exist in someone's home directory.

This enables reliable caching and remote execution when the action's behavior actually satisfies the necessary assumptions.

**Traditional build:** It works on my machine.

**Bazel:** Your machine is not an acceptable dependency declaration.

## XXVII. Buck2: The Graph Has Been Reconsidered

Buck2 is a large-scale build system developed at Meta, with a Rust implementation, Starlark-based build definitions, incremental computation, and support for remote caching and execution.

It shares many high-level ambitions with Bazel while making distinct architectural choices.

| Buck2 concept | Description |
|---|---|
| Buck2 daemon | Your build infrastructure would like to remain operational between requests. |
| `BUCK` file | This package has declared its targets. |
| Cell | A repository-like portion of the build universe has acquired an explicit identity. |
| `.buckconfig` | The build infrastructure has additional administrative settings. |
| Starlark | The build descriptions have acquired a controlled programming language. |
| Rule implementation | A target's declared attributes must be translated into providers and actions. |
| Provider | Structured information has been issued to downstream targets. |
| `DefaultInfo` | The target has supplied its ordinary output arrangements. |
| Artifact | A build input or output with an established computational identity. |
| Declared artifact | An output has been promised before its contents exist. |
| Bound artifact | The promised output has been assigned a producing action. |
| Analysis | Determine the configured target's providers and required actions. |
| Execution | Actually perform the actions. |
| Anonymous target | A rule has requested additional analysis without requiring an ordinary named build target. |
| BXL | Build-system introspection and automation have acquired a programmable interface. |
| DICE | Incremental computation has acquired a dedicated dependency-tracking engine. |
| Remote execution | The action has been assigned to infrastructure elsewhere. |
| Materialization | The artifact's contents have finally been brought into the required local filesystem arrangement. |
| Deferred materialization | The artifact exists computationally. Its physical presence can wait. |

### DICE

Buck2's incremental computation engine tracks dependencies between computations and supports reusing results when the relevant dependencies remain valid.

Instead of treating every build invocation as an entirely new administrative undertaking, the build system retains and updates a computational model.

You changed one source file.

Buck2 would like to determine exactly which previous conclusions are no longer valid.

This is not merely incremental compilation.

This is incremental knowledge.

### BXL

Most build systems provide a fixed collection of commands for inspecting or interacting with the build graph.

Buck2 additionally provides BXL, a Starlark-based scripting interface for programmable interaction with build-system information and operations.

Your build graph is no longer merely something you query.

It has become a computational environment in which you can write additional tooling.

The build system has acquired an API for building tools about the build system.

Excellent.

### The artifact that exists without being present

An action may have produced an artifact whose contents are available through remote storage.

The build system may know its identity and relevant metadata without immediately materializing those contents locally.

The artifact exists.

The artifact may not yet occupy the expected local filesystem path.

Its contents can be materialized when required.

The [filesystem installment](filesystems-but-existential.html) has requested a crossover episode.

### Bazel versus Buck2

| Concern | Bazel | Buck2 |
|---|---|---|
| Implementation | A mature build infrastructure primarily implemented in Java. | A rearchitected build infrastructure primarily implemented in Rust. |
| Incremental evaluation | Skyframe. | DICE. |
| Build language | Starlark. | Starlark. |
| External organization | Repositories and modules. | Cells and associated configuration arrangements. |
| Graph inspection | Query, configured query, and action query facilities. | Query facilities and programmable BXL tooling. |
| Distributed builds | Remote caching and execution. | Remote caching and execution. |
| Shared philosophy | Declare the relevant computation. | Declare the relevant computation. |

Both systems are attempts to make large-scale software builds behave like disciplined computational infrastructure rather than a sequence of hopeful shell commands.

Their differences are considerably more interesting than a benchmark showing which one built a particular repository faster.

Naturally, someone will publish that benchmark.

## XXVIII. Hermeticity: Your Laptop Is Not an Input

A hermetic build action is intended to depend only on the inputs and environmental properties explicitly supplied to it.

The objective is to prevent hidden dependencies from changing the result.

| Hidden dependency | Description |
|---|---|
| System compiler | The developer happened to have a particular version installed. |
| Global header | Someone's operating system supplied additional material. |
| Environment variable | The build inherited a private opinion. |
| Current working directory | The build developed a geographical dependency. |
| Absolute path | The developer's home directory has become part of the artifact. |
| Current time | The build has acquired a historical identity. |
| Random seed | The build has introduced uncertainty. |
| Network request | The outside world has been invited into the computation. |
| Locale | Text processing has acquired regional preferences. |
| Filesystem iteration order | The directory entries arrived in an order nobody promised. |
| CPU feature detection | The build machine's hardware has influenced the output. |
| Undeclared generated file | A previous build has left behind useful archaeological evidence. |

### Hermeticity versus reproducibility

Hermeticity concerns controlling dependencies and environmental influences.

Reproducibility concerns obtaining equivalent, often bit-for-bit identical, outputs under defined conditions.

Determinism concerns whether the same relevant inputs produce the same result.

These properties are related.

They are not interchangeable.

A sandboxed action can still produce nondeterministic output.

A non-hermetic build can coincidentally produce reproducible output.

The terminology matters.

The marketing presentation will use all three words interchangeably.

## XXIX. Remote Caching: Someone Already Did Your Homework

A build action has inputs, a command, relevant configuration, and expected outputs.

If its identity can be determined reliably, and its result is reusable, the build system can avoid executing it again.

| Concept | Description |
|---|---|
| Content digest | Your bytes have acquired a mathematical identity. |
| Content-addressable storage | Objects are retrieved according to their contents rather than arbitrary names. |
| Action digest | This computational arrangement has acquired an identity. |
| Action cache | We remember the results of previously identified computations. |
| Cache hit | Someone already performed this work. |
| Cache miss | Someone must perform this work. |
| Merkle tree | Your directory structure has acquired recursively derived identities. |
| Deduplication | Identical content does not require multiple independent copies. |
| Cache eviction | Your historical computation has exceeded its accommodation privileges. |
| Cache poisoning | An allegedly reusable result is not the trustworthy result it claims to be. |
| Cache namespace | These computations belong to a particular administrative population. |
| Materialization | Retrieve the artifact's contents when they are actually required. |

### CAS versus action cache

The content-addressable store remembers bytes.

The action cache remembers which outputs were associated with a particular computation.

These are different responsibilities.

The action cache may tell you that an action produced a particular artifact.

The CAS provides the artifact's contents.

One remembers what happened.

The other remembers the evidence.

### The ideal cache hit

The programmer modifies a comment.

The affected source file changes.

Compilation may need to execute again.

The resulting object file is identical.

Downstream actions may be able to reuse their previous results, depending on the build system and how their inputs are represented.

The build infrastructure has successfully determined that the programmer's contribution had no computational significance.

## XXX. Remote Execution: Your Compiler Has Gone to Work Elsewhere

| Concept | Description |
|---|---|
| REAPI | Distributed build execution has acquired a standardized protocol. |
| Worker | Another computer has accepted your computational assignment. |
| Scheduler | Your assignments have entered a distributed queue. |
| Execution platform properties | The worker must satisfy the action's environmental requirements. |
| Input root | Here is the filesystem material required for this computation. |
| Action result | Here are the outputs and relevant execution records. |
| Execution timeout | The computation has exceeded its allocated patience. |
| Persistent worker | We would prefer not to repeatedly initialize the same tool. |
| Dynamic execution | Local and remote execution may compete under an applicable scheduling strategy. |
| Remote cache lookup | Before doing the work, establish whether the work has already been done. |
| Network overhead | The remote computation was fast. Moving the inputs and outputs was a separate undertaking. |
| Critical path | This sequence of dependent actions determines the build's unavoidable sequential duration. |

### The remote execution experience

Your laptop has eight CPU cores.

Your build infrastructure has access to hundreds of remote execution slots.

You request a build.

The dependency graph contains a long sequential chain of generated-code actions.

Most workers remain idle.

The build is constrained by its critical path.

You have acquired an enormous quantity of computational capacity.

You have not acquired additional parallelism.

Amdahl's law has entered the conversation. If $p$ is the parallelizable fraction of the work and $N$ is the number of workers:

$$
S(N) = \frac{1}{(1-p) + p/N}
$$

## XXXI. Build Graphs: Competitive Programming with Actual Consequences

A build can be modeled, at an appropriate level of abstraction, as a graph of computational dependencies.

This introduces a familiar collection of algorithmic problems.

| Algorithmic concept | Build-system interpretation |
|---|---|
| DAG | The ordinary action dependency graph should not contain cycles. |
| Topological ordering | Execute work after its prerequisites are satisfied. |
| Kahn's algorithm | Maintain the set of currently eligible actions. |
| DFS | Investigate dependency relationships recursively. |
| Reverse dependencies | Who will care if this thing changes? |
| Reachability | Which computations are relevant to the requested outputs? |
| Cycle detection | Your build has developed a circular administrative obligation. |
| Critical path | The longest relevant dependency chain is limiting our ambitions. |
| Incremental invalidation | Determine which previous conclusions may no longer be valid. |
| Memoization | We have evaluated this computation already. |
| Dynamic programming | Reuse the solutions to overlapping computational subproblems. |
| Hashing | Establish compact identities for computational inputs. |
| Work stealing | Idle workers would like assignments from busier workers. |
| Resource-constrained scheduling | CPU time is not the only scarce resource. |
| Graph partitioning | We would like related computations to remain administratively close. |

### The competitive programming interpretation

Given a dependency graph with weighted vertices, a finite number of workers, memory constraints, cached results, platform restrictions, dynamic dependencies, and nonuniform communication costs, minimize total execution time.

Constraints:

The graph may contain millions of nodes.

The graph changes continuously.

The input representation is several million lines of source code.

Some dependencies are discovered during evaluation.

The worker speeds are not necessarily identical.

The cost estimates are imperfect.

The users would like the result immediately.

There is no test-case generator.

There is no editorial.

The judge is the entire engineering organization.

## XXXII. Incremental Compilation: Please Do Less Work

| Mechanism | Description |
|---|---|
| Incremental compilation | Only reconsider the relevant portions of the program. |
| Dependency tracking | Remember which computations relied on which information. |
| Fingerprinting | Establish compact identities for relevant computational state. |
| Change pruning | An input changed, but the relevant output did not. Stop propagating the disturbance. |
| Query-based compilation | Compiler operations have become memoizable computational requests. |
| Red-green evaluation | Determine whether a previously computed result remains valid. |
| Precompiled header | We would prefer not to repeatedly parse the same enormous collection of declarations. |
| C++ modules | Header-based compilation has acquired an alternative organizational model. |
| Unity build | Several source files have been combined to reduce repeated compilation work. |
| Compiler daemon | The compiler would like to remain initialized. |
| Incremental linking | We would prefer not to reconstruct every aspect of the executable. |
| ccache | This compilation looks suspiciously familiar. |
| sccache | This compilation looks suspiciously familiar, possibly to another machine. |
| distcc | Someone else's CPU can perform certain compilation work. |
| Icecream | Distributed compilation has acquired additional coordination infrastructure. |

### The C++ header problem

One source file includes a header.

That header includes another header.

The second header includes several more headers.

Every translation unit repeats some portion of this process.

The project contains thousands of translation units.

The compiler has parsed the same declarations an extraordinary number of times.

C++ has spent decades developing methods of making this arrangement less expensive.

The competitive programmer has included `bits/stdc++.h` in a twelve-line solution.

## XXXIII. Dependency Management: The Graph Has Versions

| Mechanism | Description |
|---|---|
| Semantic versioning | Version numbers have been assigned contractual expectations. |
| Lockfile | We have recorded the dependency decisions. Please stop reconsidering them. |
| Transitive dependency | Your dependency has dependencies. |
| Diamond dependency | Two branches of your dependency graph would like the same underlying component. |
| Version conflict | The branches disagree about which component version should exist. |
| SAT solver | Dependency resolution has become a Boolean satisfiability problem. |
| PubGrub | Dependency incompatibilities have acquired a conflict-driven explanation mechanism. |
| Minimal version selection | We have selected a specific version-resolution philosophy. |
| Vendoring | Your dependencies have been brought into local custody. |
| Registry | External packages have acquired a distribution institution. |
| Source pinning | We would like to refer to precisely this historical revision. |
| Integrity hash | We would like evidence that the retrieved bytes match the expected bytes. |
| ABI compatibility | Your compiled dependencies must agree on more than their source-level interfaces. |

Dependency resolution is a graph problem with constraints.

Some dependency systems permit multiple versions of a package to coexist.

Others require stronger forms of agreement.

A successful resolution does not necessarily establish that the resulting software behaves correctly.

The graph is satisfiable.

The application may still be terrible.

## XXXIV. Nix and Guix: The Build Has Become a Mathematical Object

| Concept | Description |
|---|---|
| Derivation | A formal description of a build computation. |
| Nix store | Build artifacts have been granted uniquely identified, largely immutable accommodation. |
| Store path | Your artifact has acquired an identity derived from its relevant construction or content arrangement. |
| Closure | Your artifact has brought all its referenced runtime dependencies. |
| Substituter | Someone else may have already produced this store object. |
| Binary cache | We remember the outputs of previous builds. |
| Fixed-output derivation | The expected output content has been specified in advance. |
| Flake | Your Nix project has acquired a standardized input and output structure. |
| Flake lock | Your external input revisions have been recorded. |
| Overlay | We would like to modify the package set's interpretation of itself. |
| Garbage collection | Unreferenced store objects may be retired. |
| GC root | This object and its referenced dependencies remain administratively relevant. |
| Guix graft | Certain dependency relationships may be adjusted without rebuilding everything from scratch. |

Traditional package management asks which version of a library is installed.

Nix-style package management can accommodate multiple builds with different dependency identities in separate store paths.

The question becomes which particular dependency closure the program refers to.

This is a sophisticated solution.

It has also introduced the experience of discovering that your system contains fourteen versions of something you thought you installed once.

## XXXV. Build Performance: The Benchmark Is Also a Build

| Metric | Description |
|---|---|
| Clean build | Assume we remember nothing. |
| Incremental build | Assume we remember the relevant previous work. |
| Null build | Nothing changed. How long does it take to establish that nothing changed? |
| Analysis time | How long did we spend deciding what to do? |
| Execution time | How long did we spend actually doing it? |
| Cache hit rate | How often did we successfully avoid doing it? |
| Critical-path duration | How much sequential work could not be parallelized away? |
| CPU utilization | How much of the available computational capacity was occupied? |
| Peak RSS | How much memory did the process require at its most ambitious moment? |
| I/O throughput | How quickly could the build move its physical data? |
| Remote queue time | How long did the computation wait for another computer? |
| Materialization time | How long did it take to bring the resulting bytes into the required location? |
| Developer feedback latency | How long until the programmer knows whether their one-line change was acceptable? |

### Benchmark methodology

A clean build, an incremental build, and a null build measure substantially different properties.

A cold remote cache and a warm remote cache are different circumstances.

A warm daemon and a newly initialized daemon are different circumstances.

A repository with abundant independent actions and a repository dominated by a long critical path are different circumstances.

The benchmark author has selected one circumstance.

The internet has declared a winner.

## XXXVI. Debugging Optimized Code: Your Variable Has Achieved Enlightenment

| Debugging concept | Description |
|---|---|
| DWARF | Your executable has acquired extensive historical documentation. |
| PDB | Windows debugging information has been granted its own database. |
| Source map | The generated program remembers aspects of its original identity. |
| Breakpoint | Please suspend execution here, if this location still exists meaningfully. |
| Watchpoint | Please notify me when this memory is accessed or modified as requested. |
| Inlined frame | The function was never called in the ordinary machine-level sense, but we can reconstruct its conceptual presence. |
| Optimized-out variable | Your variable was computationally unnecessary or no longer has a recoverable location. |
| Frame pointer omission | The stack frame has declined to maintain certain traditional paperwork. |
| Unwind information | We have provided alternative documentation for reconstructing call frames. |
| Split DWARF | The biography has been moved into separate files. |
| Debug symbol server | Your executable's biography lives elsewhere. |

### The optimized debugging experience

You place a breakpoint on line 47.

The debugger stops at line 51.

You step forward.

The debugger returns to line 43.

You inspect a variable.

```text
<optimized out>
```

You inspect the assembly.

The compiler has merged two functions, removed a branch, unrolled a loop, and allocated the remaining values according to a register assignment that no longer resembles your source-level variable declarations.

The program is executing correctly.

Your mental model has failed to compile.

## XXXVII. Sanitizers: Runtime Investigations

| Tool | Description |
|---|---|
| AddressSanitizer | Your memory access has violated the applicable territorial arrangements. |
| UndefinedBehaviorSanitizer | Your execution has encountered a detectable category of semantic misconduct. |
| MemorySanitizer | Your computation has become dependent on insufficiently initialized information. |
| ThreadSanitizer | Your threads have developed incompatible interpretations of synchronization. |
| LeakSanitizer | Some allocations have unresolved retirement arrangements. |
| Valgrind Memcheck | We are conducting a comprehensive investigation into your memory behavior. Please allocate additional time. |
| Static analyzer | We would like to investigate possible failures without executing the ordinary program. |
| Fuzzer | We have generated inputs that the programmer did not emotionally prepare for. |
| Coverage instrumentation | We would like to know which parts of the program have actually been exercised. |

Sanitizers introduce additional instrumentation to detect certain classes of runtime errors.

They are enormously useful.

They do not prove the absence of bugs.

A clean sanitizer run means that the executed workload did not trigger a reported violation under the applicable instrumentation.

The distinction is important.

The release announcement will describe the software as thoroughly tested.

## XXXVIII. Compiler Correctness: Who Judges the Judge?

| Technique | Description |
|---|---|
| Differential testing | Several compilers have been asked the same question. |
| Random program generation | The compiler has received a program no human would ordinarily write. |
| Csmith | Random C programs have been generated with efforts to avoid relevant undefined behavior. |
| YARPGen | Compiler optimizers have been presented with elaborate generated computations. |
| EMI testing | Equivalent behavior under selected inputs has become a testing strategy. |
| Translation validation | Verify that a particular transformation preserves the required semantics. |
| Alive2 | LLVM transformations have been subjected to formal investigation. |
| Superoptimization | Search for a more efficient equivalent implementation. |
| CompCert | A substantial portion of compiler correctness has been established through machine-checked proofs. |
| SMT solver | Your semantic disagreement has become a logical satisfiability problem. |
| Miscompilation | The compiler has produced code that does not preserve the required behavior. |
| Regression test | We have documented this historical embarrassment so it does not recur. |

The programmer suspects a compiler bug.

In many cases, the programmer eventually discovers undefined behavior or another incorrect assumption in their own program.

Occasionally, the programmer is correct.

This is particularly satisfying because the institution responsible for judging the programmer has itself been found guilty.

The compiler's bug tracker has acquired another test case.

## XXXIX. The Fundamental Laws of Compilation and Build Engineering

**First law:** A compiler translates the program you wrote, according to the applicable semantics, not the program you intended to write.

**Second law:** Syntactic correctness does not imply semantic correctness.

**Third law:** Semantic correctness does not imply algorithmic correctness.

**Fourth law:** Algorithmic correctness does not imply acceptable performance.

**Fifth law:** A compiler optimization is not necessarily an improvement for every workload.

**Sixth law:** Every sufficiently ambitious intermediate representation eventually develops additional intermediate representations.

**Seventh law:** Every sufficiently powerful type system eventually becomes a compiler-performance problem.

**Eighth law:** The fastest instruction is the instruction the compiler proved unnecessary.

**Ninth law:** The fastest compilation is the compilation the build system proved unnecessary.

**Tenth law:** The fastest remote execution is a cache hit.

**Eleventh law:** Parallel execution cannot eliminate a genuinely sequential dependency chain.

**Twelfth law:** A dependency graph is only as trustworthy as its representation of the actual dependencies.

**Thirteenth law:** An undeclared input is a future debugging session.

**Fourteenth law:** A cache hit is useful only if the cached result is valid for the computation being requested.

**Fifteenth law:** Hermeticity, determinism, and reproducibility are related engineering objectives, not synonyms.

**Sixteenth law:** Every sufficiently ambitious build system eventually becomes an incremental computation engine.

**Seventeenth law:** Every sufficiently ambitious incremental computation engine eventually develops graph-inspection tooling.

**Eighteenth law:** Every sufficiently ambitious graph-inspection tool eventually becomes programmable.

**Nineteenth law:** Your build system's performance cannot be summarized by a single clean-build benchmark.

**Twentieth law:** The compiler's cost model is an approximation. The processor is the final authority.

**Twenty-first law:** Undefined behavior is not a portable method of expressing unconventional intentions.

**Twenty-second law:** The linker is where declarations meet accountability.

**Twenty-third law:** Debug information describes a relationship between source and executable behavior. It cannot guarantee that every source-level abstraction survives optimization.

**Twenty-fourth law:** The build configuration is software. Treating it as something other than software does not exempt it from software engineering problems.

**Twenty-fifth law:** The existence of remote execution does not guarantee that executing remotely is worthwhile.

**Twenty-sixth law:** The number of available workers is irrelevant to an action that cannot begin until its predecessor finishes.

**Twenty-seventh law:** The dependency that was not declared is frequently the dependency that matters.

**Twenty-eighth law:** A successful build establishes that a particular build succeeded.

**Twenty-ninth law:** Sometimes it actually is a compiler bug.

**Thirtieth law:** The build system exists to build the application. The application does not exist to justify the build system.

---

Humanity has developed compilers capable of transforming sophisticated mathematical abstractions into specialized machine instructions, proving properties of programs, allocating scarce hardware resources, and optimizing computational workloads across heterogeneous architectures.

We have developed build systems capable of maintaining enormous dependency graphs, incrementally evaluating computational relationships, distributing work across thousands of processors, and identifying reusable artifacts through cryptographic content digests.

We have formal grammars, intermediate representations, data-flow analysis, graph algorithms, abstract interpretation, distributed schedulers, hermetic toolchains, and content-addressable storage.

And yet, somewhere, an engineer is staring at a terminal.

They have configured Bazel.

They have configured remote execution.

They have configured the remote cache.

They have established hermetic toolchains.

They have inspected the configured target graph.

They have investigated the action graph.

They have examined the execution logs.

They have verified the dependency declarations.

They have determined that the build infrastructure is functioning exactly as intended.

The compiler reports:

```text
error: expected ';'
```

The build took 0.17 seconds.

*Silicon. Judged.*

*Graph. Evaluated.*

*Semicolon. Missing.*
