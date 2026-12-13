---
title: Programming Languages, but Personal
date: 2026-12-06
description: An unnecessarily disrespectful examination of humanity's methods of instructing silicon.
tags: programming languages, compilers, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful examination of humanity's methods of instructing silicon.*

A programming language is a formal system through which humans express computational intent.

Ideally, this system should be expressive, efficient, predictable, readable, portable, and resistant to human error.

Unfortunately, every programming language was designed by humans.

The result is several thousand languages, each representing a different interpretation of which mistakes the programmer should be permitted to make.

## I. The Major Offenders

| Language | Description |
|---|---|
| C | Trust the programmer. |
| C++ | Trust the programmer, subject to several thousand pages of contractual obligations. |
| Rust | We have reviewed the programmer's request and cannot approve it. |
| Python | Trust the programmer until runtime. |
| Java | The programmer must establish an organizational hierarchy first. |
| C# | Java, but Microsoft has opinions and a surprisingly competent language design team. |
| JavaScript | Trust is a loosely typed concept. |
| TypeScript | We have introduced compile-time trust issues to JavaScript. |
| Go | Your problem does not require that many language features. |
| Zig | We trust the programmer, but would prefer that they explicitly acknowledge the consequences. |
| Swift | Objective-C has been subjected to a comprehensive modernization initiative. |
| Objective-C | C has developed a messaging system and an enthusiasm for square brackets. |
| Kotlin | Java, but someone has been listening to the complaints. |
| Ruby | Programming should make the programmer happy. Performance is a separate conversation. |
| PHP | The website works. Please do not investigate why. |
| Perl | Your regular expression has acquired a programming language. |
| Lua | A programming language small enough to accidentally embed in something. |
| Haskell | The programmer must demonstrate mathematical purity. |
| OCaml | Functional programming, but we occasionally have things to do. |
| F# | OCaml has acquired a Microsoft employee badge. |
| Scala | Java and Haskell have entered a complicated relationship. |
| Julia | Python users would like their numerical computations to finish. |
| R | Statistics has acquired a programming language, reluctantly. |
| MATLAB | Linear algebra with a licensing department. |
| Fortran | Your language is fashionable. Mine is simulating the atmosphere. |
| COBOL | The programmer retired in 1998. The bank is still operational. |
| Ada | Your program must survive a formal administrative review. |
| D | C++ has been reconsidered. Adoption remains under consideration. |
| Nim | Python syntax has acquired systems programming ambitions. |
| Crystal | Ruby has developed concerns about performance. |
| V | We have made simplicity a central marketing proposition. |
| Dart | Your programming language has been issued a UI framework. |
| Elixir | Ruby syntax has discovered distributed fault tolerance. |
| Erlang | The telephone exchange must remain operational. Your feelings are irrelevant. |
| Clojure | Lisp has acquired a JVM. |
| Common Lisp | Your programming language is also a programming language construction kit. |
| Scheme | Lisp, but we have removed the furniture. |
| Racket | Scheme has developed an educational institution. |
| Prolog | Tell me what is true. I'll decide what to do about it. |
| APL | The mathematician has seized control of Unicode. |
| J | APL, but your keyboard has not been consulted. |
| Assembly | The programmer has waived their right to complain. |

There is no universally superior programming language.

There are only languages whose disadvantages you have become accustomed to defending.

## II. C: The Original Trust Exercise

C provides a relatively small language, direct memory access, predictable low-level abstractions, and considerable control over the underlying machine.

It assumes that the programmer knows what they are doing.

This assumption has generated an entire cybersecurity industry.

| Feature | Description |
|---|---|
| Pointer | Here is an address. Behave. |
| Pointer arithmetic | Here is an address. Move responsibly. |
| Array | Several objects occupying consecutive territory. Bounds are your problem. |
| C string | Characters followed by a zero byte. Please remember the zero byte. |
| `malloc()` | Here is some memory. Possibly. Check. |
| `free()` | Your memory privileges have concluded. |
| `void *` | Here is an address. We have declined to specify what lives there. |
| `struct` | Several related objects have been granted shared accommodation. |
| `union` | Several interpretations of the same accommodation. |
| `typedef` | This thing has acquired an alias. |
| `volatile` | Certain accesses must remain observable. This is not a synchronization primitive. |
| `restrict` | I promise these pointers obey the applicable aliasing restrictions. Please optimize accordingly. |
| Preprocessor | Text substitution with constitutional authority. |
| Header file | Here is a description of something that may exist elsewhere. |
| Undefined behavior | The language standard has concluded its involvement. |

C is often described as a portable assembly language.

This description is attractive, provided you do not investigate the C abstract machine, aliasing rules, integer promotions, object lifetimes, or the optimizer's interpretation of your intentions.

C is a high-level language that gives you enough low-level control to discover why high-level languages were invented.

### The C string

Other languages store strings with associated length information.

C has selected a different arrangement.

Continue reading memory until you encounter a zero byte.

The zero byte is an essential component of this agreement.

Please include it.

## III. C++: Backward Compatibility as a Constitutional Crisis

C++ began as an effort to extend C with additional abstractions.

It subsequently developed object-oriented programming, generic programming, compile-time programming, functional programming facilities, concepts, coroutines, modules, and several competing methods of initializing an integer.

The language is no longer merely a tool.

It is a jurisdiction.

| Feature | Description |
|---|---|
| Class | Your data has acquired an organizational structure. |
| Constructor | An object has been introduced to existence. |
| Destructor | An object is concluding its administrative responsibilities. |
| RAII | Resource management has been attached to object lifetimes. |
| Reference | An alias with additional contractual obligations. |
| Rvalue reference | This object may be prepared to relinquish its possessions. |
| Move semantics | We would prefer not to duplicate the furniture. |
| `std::move` | I hereby authorize this expression to be treated as movable. Whether anything moves is a separate matter. |
| Perfect forwarding | Preserve the expression's relevant value-category properties throughout the administrative process. |
| Template | A program that generates a program. |
| Template specialization | Except in this particular circumstance. |
| SFINAE | Failure is acceptable, provided it occurs in the correct jurisdiction. |
| Concepts | Templates have acquired admission requirements. |
| `constexpr` | This computation may happen before the program runs. |
| `consteval` | This computation must happen during compilation. |
| `constinit` | This initialization must satisfy static-initialization requirements. |
| `auto` | The compiler knows. |
| `decltype` | I would like to know what the compiler knows. |
| `decltype(auto)` | I would like to know precisely what the compiler knows, including the inconvenient reference semantics. |
| Lambda | A function has arrived without establishing a permanent identity. |
| Coroutine | A function has requested permission to suspend its existence. |
| Multiple inheritance | Your object has a complicated family history. |
| Virtual inheritance | The family history has required legal intervention. |
| Operator overloading | Addition is now subject to local interpretation. |
| Exception | Normal control flow has been suspended pending investigation. |
| `noexcept` | I have made a commitment regarding exceptional circumstances. |
| `std::optional` | There may be a thing. |
| `std::variant` | There is one of several things. |
| `std::any` | There is a thing. We will investigate its identity later. |
| `std::expected` | There is either a result or a documented disappointment. |

### The C++ initialization problem

There are several ways to initialize an object in C++.

They are not interchangeable.

Some invoke constructors.

Some perform aggregate initialization.

Some reject narrowing conversions.

Some prefer initializer-list overloads.

Some declarations that look like object initialization are actually function declarations.

The language has developed a named grammatical phenomenon called the *most vexing parse*.

This is not a joke.

The joke is that the phenomenon required a name.

### The value category problem

| Category | Description |
|---|---|
| lvalue | A glvalue that is not an xvalue. |
| xvalue | A glvalue whose resources may be reused. |
| prvalue | An expression that computes a value or initializes an object. |
| glvalue | An expression that determines the identity of an object or function. |
| rvalue | A prvalue or an xvalue. |

These definitions are technically meaningful.

They also resemble a legal dispute over whether an expression possesses an identity, whether that identity is about to expire, and whether its possessions can be reassigned.

You wanted to avoid copying a vector.

### The C++ standards committee

C++98 established the original international standard.

C++11 substantially modernized the language.

C++14 refined the modernization.

C++17 added further refinements.

C++20 introduced major architectural features.

C++23 continued the process.

At no point did the language become smaller.

### Competitive programming C++

| Construct | Competitive programming interpretation |
|---|---|
| `#include <bits/stdc++.h>` | I would like the entire GNU standard-library header ecosystem, please. |
| `using namespace std;` | Namespace collisions are tomorrow's problem. |
| `using ll = long long;` | We have been hurt by integer overflow before. |
| `vector` | Array, but my initial estimate was wrong. |
| `pair` | Two things. |
| `tuple` | Several things. Naming them would take too long. |
| `map` | Red-black tree, usually, with respectable administrative overhead. |
| `unordered_map` | Expected constant time. The word *expected* is doing considerable work. |
| `set` | I would like my existential questions answered in logarithmic time. |
| `multiset` | Several identical things are permitted to exist. |
| `priority_queue` | Management has established an ordering. |
| `bitset` | We have converted sixty-four Boolean operations into one machine-word operation, approximately. |
| `lower_bound` | Find the first thing that is not smaller than this thing. |
| `upper_bound` | Find the first thing that is strictly larger than this thing. |
| `__int128` | We have been hurt by integer overflow again. |
| `ios::sync_with_stdio(false)` | Input and output have been released from certain historical obligations. |

A competitive programmer will happily implement a persistent segment tree with lazy propagation, custom hashing, and coordinate compression.

They will then lose twenty minutes because they forgot that `priority_queue` is a max-heap by default.

## IV. Rust: The Programmer Is Under Investigation

Rust's central proposition is that many classes of memory-safety and concurrency errors can be prevented through static analysis without requiring a tracing garbage collector.

This is an excellent proposition.

It does, however, require the programmer to demonstrate that their code satisfies the relevant rules.

| Feature | Description |
|---|---|
| Ownership | Who is responsible for this object? |
| Borrowing | You may temporarily use someone else's object. |
| Shared reference | Several people may observe this object, subject to interior-mutability rules. |
| Mutable reference | Exclusive access has been granted. |
| Lifetime | How long does this arrangement remain valid? |
| Borrow checker | Please provide evidence. |
| `Copy` | This object may be duplicated implicitly. |
| `Clone` | This object may be duplicated explicitly. |
| `Drop` | This object's affairs are being concluded. |
| `Option<T>` | There may not be a thing. Please acknowledge this. |
| `Result<T, E>` | Something may go wrong. Please acknowledge this as well. |
| `unwrap()` | I have decided not to acknowledge this. |
| `expect()` | I have decided not to acknowledge this, but have prepared a statement. |
| `unsafe` | The compiler has delegated certain safety obligations to you. |
| Trait | This type has demonstrated particular capabilities. |
| Trait bound | Applicants must demonstrate these capabilities. |
| `dyn Trait` | The applicant's concrete identity is not currently relevant. |
| `Send` | This value may cross a thread boundary. |
| `Sync` | Shared references to this value may cross thread boundaries. |
| `Rc<T>` | Several owners, within one thread. |
| `Arc<T>` | Several owners, with atomic administrative paperwork. |
| `RefCell<T>` | Borrow checking has been rescheduled for runtime. |
| `Pin<P>` | This pointee has acquired restrictions on relocation. |
| `Box<T>` | This value has been granted heap accommodation. |

### The Rust development cycle

1. Write code.
2. Receive a detailed compiler diagnostic.
3. Understand the diagnostic.
4. Discover that understanding the diagnostic does not immediately imply knowing how to restructure the program.
5. Restructure the program.
6. Compile successfully.
7. Discover that the original design was unnecessarily complicated.

The compiler was right.

This does not necessarily improve your mood.

### Rust versus C++

**C++:** You may do this, but the consequences depend on whether you have satisfied the language's requirements.

**Rust:** Please demonstrate that you have satisfied the requirements.

**C++ programmer:** I know what I'm doing.

**Rust compiler:** That is not a proof.

## V. Python: We Have Delegated the Details

Python emphasizes readability, expressiveness, and rapid development.

It allows programmers to describe sophisticated computations with relatively little source code.

The underlying computational work has not necessarily become smaller.

It has simply become someone else's responsibility.

| Feature | Description |
|---|---|
| Dynamic typing | We will investigate the object's capabilities when required. |
| Duck typing | If it behaves appropriately, its ancestry is irrelevant. |
| Type hints | We have provided advisory documentation for static analysis. |
| Indentation | Whitespace has acquired grammatical authority. |
| List comprehension | A loop has become a sentence. |
| Generator | I will produce the values when you ask for them. |
| Decorator | This function has been administratively wrapped. |
| Metaclass | Your class has a class. |
| Descriptor | Attribute access has acquired programmable behavior. |
| `__init__` | Your newly created object requires initialization. |
| `__new__` | Your object requires creation. |
| `__getattr__` | We couldn't find that attribute. Perhaps you have an alternative interpretation. |
| `__getattribute__` | All ordinary attribute access is now subject to your intervention. |
| `*args` | An unspecified number of things. |
| `**kwargs` | An unspecified number of named things. |
| `None` | There is no value. This absence is itself an object. |
| GIL | In traditional CPython builds, Python bytecode execution has a global administrative bottleneck. |
| NumPy | Python has delegated arithmetic to compiled code. |
| PyTorch | Python has delegated arithmetic to a graphics card. |
| Cython | Python has developed performance-related ambitions. |
| PyPy | Python has acquired a different runtime philosophy. |
| `pip` | Someone on the internet has written the code already. |
| Virtual environment | Your dependencies have been granted their own jurisdiction. |

### Python performance

**Python:** This computation requires several billion floating-point operations.

**NumPy:** Fine.

**Python:** I have implemented the inner loop myself.

**NumPy:** Why?

### The Python type system

A variable may refer to an integer.

It may subsequently refer to a string.

It may subsequently refer to a function.

The variable is not particularly concerned.

The function that receives it may become concerned later.

### The mutable default argument

Python evaluates default argument expressions when the function is defined.

A mutable default object can therefore persist across multiple calls.

```pycon
>>> def remember(item, history=[]):
...     history.append(item)
...     return history
...
>>> remember("first")
['first']
>>> remember("second")
['first', 'second']
```

The programmer expected a new list.

The list remembers.

Python has introduced historical continuity to a function that was not supposed to have historical continuity.

## VI. Java: Object-Oriented Bureaucracy

Java was designed around portability, managed memory, static typing, and a virtual machine.

It also inspired an enterprise software ecosystem in which the number of classes required to perform an operation can exceed the number of operations being performed.

| Feature | Description |
|---|---|
| JVM | Your program has brought its own abstract computer. |
| Bytecode | Machine instructions for a machine that may not physically exist. |
| JIT | We have observed your program long enough to begin making assumptions. |
| Garbage collector | Abandoned objects will be collected according to administrative policy. |
| Interface | A contractual obligation without a complete implementation. |
| Abstract class | A partially constructed organizational structure. |
| Factory | An object responsible for creating objects. |
| Abstract factory | An abstraction over objects responsible for creating objects. |
| Dependency injection | Your dependencies will be assigned externally. |
| Reflection | The program would like to inspect its own administrative structure. |
| Annotation | Metadata has been attached to the paperwork. |
| Checked exception | Your function must declare certain categories of possible disappointment. |
| Type erasure | Your generic type information has undergone partial administrative removal. |
| Record | We have rediscovered the convenience of a small data container. |
| Sealed class | Inheritance has been restricted to approved applicants. |
| Virtual thread | We would like concurrency without allocating an operating-system thread to every task. |
| `NullPointerException` | The reference was a promise without an object. |
| Spring | Your application has become an ecosystem of managed dependencies. |
| Maven | XML has acquired responsibility for your build. |
| Gradle | Your build system has become programmable enough to require debugging. |

Java is a reasonably elegant language in many respects.

Unfortunately, some of its users have interpreted object-oriented programming as a requirement to introduce an intermediary object between every two existing objects.

### Enterprise architecture

You need to send an email.

First, define an interface representing the capability to send an email.

Then implement the interface.

Then configure the implementation.

Then inject the implementation into the service.

Then expose the service through a controller.

Then configure the controller.

Then write an integration test that starts the application context.

The email has not been sent.

The architecture is excellent.

## VII. JavaScript: Reality Is Subject to Coercion

JavaScript was originally created to provide scripting capabilities within web browsers.

It subsequently escaped the browser, acquired server runtimes, desktop application frameworks, mobile application frameworks, build systems, and an enormous dependency ecosystem.

The escape was successful.

Containment remains impossible.

| Feature | Description |
|---|---|
| `var` | Function scope and historical consequences. |
| `let` | Block scope. We have learned something. |
| `const` | The binding is constant. The object may have other plans. |
| `undefined` | A value has not been provided. |
| `null` | The absence of a value has been explicitly provided. |
| `NaN` | A number that is not a number. |
| `typeof NaN` | Number. |
| `typeof null` | Object. Historical circumstances. |
| `==` | Let's negotiate whether these things are equal. |
| `===` | Let's not negotiate. |
| Prototype | Your object has inherited behavioral arrangements. |
| Closure | Your function remembers the environment in which it was created. |
| Promise | I will provide a result later, or formally disappoint you. |
| `async` | This function returns a promise. |
| `await` | Please suspend this function until the relevant promise settles. |
| Event loop | Everything will happen in an order. Understanding the order is your responsibility. |
| Microtask | This task has acquired preferential scheduling within the event loop. |
| `this` | Context-dependent identity. |
| Arrow function | The surrounding `this` arrangement has been retained. |
| Destructuring | Your object has been administratively disassembled. |
| Spread syntax | Your collection has been encouraged to distribute itself. |

### JavaScript arithmetic

```js
0.1 + 0.2; // 0.30000000000000004
```

This is not uniquely JavaScript's fault.

IEEE 754 has entered the conversation.

JavaScript receives considerable blame for floating-point behavior shared by numerous other languages.

It has, admittedly, provided enough independent reasons for concern.

### JavaScript equality

JavaScript provides an abstract equality operation that can perform type coercion.

The rules are formally specified.

The fact that a behavior is formally specified does not guarantee that a human being will find it intuitive.

### TypeScript

TypeScript introduces a structural static type system to JavaScript.

| TypeScript feature | Description |
|---|---|
| `any` | We have temporarily suspended the purpose of TypeScript. |
| `unknown` | There is a thing. Investigate before using it. |
| `never` | There cannot be a thing. |
| Union type | One of several possible realities. |
| Intersection type | Several contractual obligations must be satisfied simultaneously. |
| Conditional type | The type system has acquired control flow. |
| Mapped type | The type system has acquired iteration. |
| Template literal type | The type system has acquired string construction. |
| Type assertion | I have provided a statement that the compiler will largely take on trust. |
| `as const` | Please preserve the literal nature of these values. |
| `satisfies` | Verify the contract without unnecessarily changing the inferred identity. |

Eventually, a sufficiently ambitious TypeScript developer stops writing JavaScript and begins writing programs that execute inside the type checker.

The original application displays a button.

## VIII. Go: The Feature Request Has Been Denied

Go was designed to provide simplicity, efficient compilation, concurrency, and practical software engineering facilities.

Its designers have repeatedly demonstrated a willingness to reject features that other language communities consider essential.

| Feature | Description |
|---|---|
| Goroutine | A concurrent task with relatively inexpensive accommodation. |
| Channel | Your goroutines have established a communications protocol. |
| `select` | Several communication operations are competing for your attention. |
| Interface | Implement the required methods. No formal declaration of allegiance necessary. |
| Struct embedding | Composition has been granted additional conveniences. |
| `defer` | Please do this when the surrounding function concludes. |
| `panic` | Normal operations have been suspended. |
| `recover` | Normal operations may be administratively restored. |
| Error return | Something went wrong. Here is a value representing it. |
| Generics | We have reconsidered a longstanding position. |
| `gofmt` | Your formatting opinions are no longer required. |
| `go mod` | Your dependencies have acquired a standardized administrative process. |
| Unused import | The compiler has noticed that you are untidy. |
| Unused local variable | The compiler has noticed that you are still untidy. |

### Go error handling

An operation may return an error.

Check the error.

Perform another operation.

Check the error.

Perform another operation.

Check the error.

The resulting program is explicit, predictable, and approximately thirty percent administrative acknowledgment.

### Go formatting

Most programming languages allow teams to argue about formatting conventions.

Go provides a canonical formatter.

The argument has been resolved by removing the decision from the participants.

Other language communities could learn something from this.

They will instead develop additional formatter configuration options.

## IX. Zig: Explicit Consequences

Zig aims to provide low-level control with a modern language design, explicit allocation, compile-time execution, and relatively little hidden control flow.

It does not attempt to prevent every mistake.

It would, however, appreciate it if the programmer could see where the mistakes might occur.

| Feature | Description |
|---|---|
| Explicit allocator | Your function must know where its memory is coming from. |
| `comptime` | The compiler has been assigned computational work. |
| Error union | This operation may succeed or provide a documented failure. |
| `try` | If this failed, return the disappointment to management. |
| `catch` | We will handle the disappointment locally. |
| `defer` | This responsibility will be fulfilled when the scope ends. |
| `errdefer` | This responsibility will be fulfilled if things go wrong. |
| Optional type | There may not be a value. |
| Sentinel-terminated pointer | The sequence has been issued an agreed stopping condition. |
| Cross-compilation | Your target architecture is a configuration choice, not necessarily a weekend project. |

**C:** Here is the memory.

**Rust:** Prove that you can use the memory safely.

**Zig:** Please specify where the memory comes from and acknowledge what you intend to do with it.

## X. Functional Programming: Mathematical Purity

Functional programming emphasizes expressions, function composition, immutable data, and various methods of reasoning about computation.

Its practitioners have discovered that many complicated software engineering problems can be expressed elegantly through mathematical abstractions.

They have also discovered that explaining these abstractions to other programmers is a separate computational problem.

| Concept | Description |
|---|---|
| Pure function | Your function has agreed not to interfere with the outside world. |
| Referential transparency | Replacing an expression with its value should not introduce surprises. |
| Immutability | The object has declined further modification. |
| Higher-order function | Your function accepts or returns other functions. |
| Currying | A multi-argument function has become a sequence of single-argument negotiations. |
| Partial application | We have supplied some of the arguments. The remaining arguments are someone else's responsibility. |
| Composition | Several functions have formed a pipeline. |
| Functor | Apply a transformation within a context. |
| Applicative | Functions and values have both acquired contexts. |
| Monad | Contextual computations can be composed according to certain laws. |
| Monoid | An associative operation and an identity element have established a formal arrangement. |
| Semigroup | The identity element was apparently unnecessary. |
| Fold | Reduce a structure according to an agreed procedure. |
| Catamorphism | The fold has acquired a category-theoretic passport. |
| Anamorphism | Generate a structure from a seed. |
| Hylomorphism | We have combined generation and reduction into a single conceptual undertaking. |
| Fixed point | Apply the function. Nothing changes. Excellent. |

### Haskell

Haskell offers a pure functional language with non-strict evaluation and a powerful static type system.

A Haskell programmer can describe an infinite list without immediately constructing every element.

This is elegant.

They can also accidentally retain enough unevaluated expressions to consume considerably more memory than anticipated.

This is educational.

| Haskell feature | Description |
|---|---|
| Lazy evaluation | We will calculate that when it becomes necessary. |
| Thunk | An outstanding computational obligation. |
| `IO` | Interacting with the outside world has been given a type. |
| `Maybe` | There may be a thing. |
| `Either` | There is one of two things, often a result or a problem. |
| Typeclass | Types must demonstrate particular operations. |
| GADT | Algebraic data types have acquired more sophisticated admission criteria. |
| Higher-kinded type | Your type constructor is itself an abstraction parameter. |
| Monad transformer | Your computational contexts have been stacked. |
| Space leak | Laziness has accumulated administrative debt. |

### The monad tutorial

A programmer learns what a monad is.

They experience a moment of conceptual clarity.

They become convinced that they can explain monads better than every existing monad tutorial.

They write another monad tutorial.

The number of monad tutorials increases.

The number of programmers who understand monads remains a subject of investigation.

## XI. Lisp: Code Is Data, Data Is Code, Parentheses Are Everything

Lisp's central insight is that programs can be represented using structures that the language itself can manipulate.

This gives Lisp macros remarkable expressive power.

It also means that a sufficiently ambitious Lisp programmer can solve a problem by developing a new language in which the problem is easier to express.

| Feature | Description |
|---|---|
| S-expression | Parentheses have become a universal representational format. |
| Cons cell | Two references. An entire civilization can be constructed from them. |
| `car` | The first thing. Historical IBM terminology. |
| `cdr` | The remaining thing. More historical IBM terminology. |
| `lambda` | A function without permanent identification. |
| `quote` | Please treat this expression as data rather than instructions. |
| `eval` | Please reconsider the previous arrangement. |
| Macro | Your source code has become input to another program. |
| Homoiconicity | The program's representation is conveniently manipulable within the language. |
| REPL | Programming as an ongoing conversation with the runtime. |
| Tail recursion | Recursion without necessarily accumulating an increasingly ambitious call stack. |

Lisp programmers frequently claim that parentheses become invisible after sufficient experience.

This is probably true.

Unfortunately, the parentheses remain visible to everyone reviewing their code.

## XII. Logic Programming: You Figure It Out

Imperative programming tells the computer what to do.

Functional programming describes computations through expressions and transformations.

Logic programming describes relationships and asks the computer to find solutions satisfying them.

| Concept | Description |
|---|---|
| Fact | This is true. |
| Rule | This is true under these circumstances. |
| Query | Is this true? |
| Unification | Can these expressions be made to agree? |
| Backtracking | That interpretation didn't work. Consider another one. |
| Cut | Stop considering alternative interpretations beyond the relevant choice point. |
| Constraint logic programming | Search, but we have supplied mathematical restrictions. |
| Negation as failure | We could not prove it. Under this operational interpretation, that is sufficient. |

Prolog can express certain search problems with extraordinary elegance.

It can also enter an infinite search because you placed two logically related clauses in an operationally unfortunate order.

The program is logically reasonable.

The execution strategy has objections.

## XIII. Numerical Languages: The Mathematicians Have Arrived

| Language | Description |
|---|---|
| Fortran | Multidimensional arrays have been receiving serious engineering attention since before your favorite language existed. |
| MATLAB | Everything is a matrix, including several things that were not originally matrices. |
| Octave | MATLAB-like numerical computing without the same licensing conversation. |
| Julia | Dynamic numerical programming with multiple dispatch and specialization ambitions. |
| R | Your statistical model has been granted a programming environment. |
| APL | A matrix operation has been compressed into several Unicode glyphs. |
| J | A matrix operation has been compressed into punctuation. |
| K | Your entire financial data pipeline has been compressed into a line that frightens new employees. |
| Wolfram Language | Your programming language has acquired a considerable quantity of mathematical knowledge. |
| Maple | Symbolic mathematics has acquired an interactive workspace. |
| SAS | Statistics has acquired an enterprise procurement department. |

Numerical programming languages are particularly entertaining because their users frequently care more about cache behavior, vectorization, memory layout, and numerical stability than developers who describe themselves as systems programmers.

The Fortran programmer has been quietly multiplying matrices for forty years.

They are not interested in your new JavaScript framework.

## XIV. Array Programming: The Keyboard Has Become Insufficient

APL treats arrays as fundamental computational objects.

Operations can apply across entire arrays without requiring the programmer to explicitly write conventional loops.

The resulting programs can be astonishingly concise.

| Concept | Description |
|---|---|
| Reduction | Apply an operation across a collection. |
| Scan | Reduction, but retain the intermediate historical records. |
| Outer product | Every element would like to meet every other element. |
| Inner product | The meeting has acquired an aggregation procedure. |
| Rank | Operations have been assigned dimensional jurisdictions. |
| Broadcasting | Smaller arrays have agreed to participate in larger arrangements. |
| Tacit programming | Functions have been composed without explicitly naming their arguments. |

An APL programmer can solve a problem in twelve characters.

A C++ programmer can solve the same problem in forty lines.

Both programmers will spend approximately the same amount of time explaining their solution.

## XV. Type Systems: Administrative Identity

| Type-system concept | Description |
|---|---|
| Static typing | Establish the relevant identities before execution. |
| Dynamic typing | Establish the relevant identities during execution. |
| Nominal typing | Your declared ancestry matters. |
| Structural typing | Your capabilities matter. |
| Duck typing | We will investigate your capabilities when necessary. |
| Type inference | The compiler will complete the paperwork. |
| Explicit typing | The programmer will complete the paperwork. |
| Subtyping | This thing may substitute for that thing under specified conditions. |
| Parametric polymorphism | We can perform this operation without caring about the concrete type. |
| Ad hoc polymorphism | We care about the concrete type and have prepared separate arrangements. |
| Covariance | The subtype relationship has been preserved. |
| Contravariance | The subtype relationship has been reversed. |
| Invariance | We have declined to extend the subtype relationship. |
| Algebraic data type | Your possible values have been described using sums and products. |
| Dependent type | Your type has developed an interest in values. |
| Refinement type | Your type has acquired additional logical restrictions. |
| Linear type | This resource must be used according to a strict accounting discipline. |
| Affine type | This resource may be used at most once. |
| Bottom type | There are no inhabitants. |
| Top type | Everyone is invited. |

### The strong versus weak typing debate

People frequently classify programming languages as strongly or weakly typed.

Unfortunately, these terms do not have a single universally accepted technical definition.

The resulting arguments often involve several participants using different definitions while insisting that everyone else is incorrect.

The type-system discussion itself has become dynamically typed.

## XVI. Evaluation Strategies: When Are We Doing This?

| Strategy | Description |
|---|---|
| Eager evaluation | Calculate it now. |
| Lazy evaluation | Calculate it when required. Remember the result where appropriate. |
| Call by value | Evaluate the argument and pass the resulting value. |
| Call by reference | The parameter refers to the caller's variable or storage. |
| Call by name | Evaluate the argument expression when used, under the relevant substitution semantics. |
| Call by need | Evaluate when required, but don't unnecessarily repeat the work. |
| Call by sharing | The object is shared. Reassigning your local binding does not reassign mine. |
| Short-circuit evaluation | We have enough information. Stop calculating. |
| Speculative execution | Calculate something before establishing whether it was necessary. |

The evaluation strategy determines when expressions are evaluated and how their results are supplied.

This is particularly important when expressions have side effects.

A programmer who does not understand the applicable evaluation rules may write code whose behavior depends on an ordering that the language never promised.

The programmer remembers writing the expressions in a particular order.

The standard remembers making no such commitment.

## XVII. Memory Management: Whose Problem Is It?

| Strategy | Description |
|---|---|
| Manual allocation | Your memory. Your problem. |
| RAII | Your object's lifetime determines its resource responsibilities. |
| Ownership | Every resource has an accountable owner. |
| Reference counting | Your object maintains a record of its social relationships. |
| Tracing GC | We will investigate which objects remain reachable. |
| Mark and sweep | Identify the relevant objects. Remove the others. |
| Mark and compact | Identify the relevant objects. Rearrange the furniture. |
| Generational GC | Younger objects are statistically more likely to become irrelevant. |
| Concurrent GC | The cleanup crew would prefer to work while the application remains operational. |
| Stop-the-world GC | Everyone stop. We are cleaning. |
| Arena allocation | All these objects share a common retirement date. |
| Region-based allocation | Memory has been organized into territories with related lifetimes. |
| Escape analysis | Does this object actually need to leave the function? |
| Stack allocation | Your temporary accommodation is tied to a call frame. |

There are two major schools of thought regarding memory management.

One believes that the programmer should explicitly manage memory.

The other believes that the runtime should manage memory automatically.

Both will eventually inspect a heap profiler.

## XVIII. Undefined Behavior: The Standard Has Left the Building

Programming languages distinguish between several categories of behavior.

The distinction matters.

| Category | Description |
|---|---|
| Well-defined behavior | The standard has made a commitment. |
| Implementation-defined behavior | The implementation must choose and document an allowed interpretation. |
| Unspecified behavior | Several interpretations are permitted. We need not tell you which was selected. |
| Undefined behavior | The standard imposes no requirements on the resulting behavior. |
| Ill-formed program | Your program does not satisfy the language's requirements. |
| Ill-formed, no diagnostic required | Your program does not satisfy the requirements, and the implementation may decline to tell you. |
| Undefined value | We need to discuss the precise language or intermediate-representation semantics before proceeding. |

### The optimization dispute

The programmer believes that their source code describes a particular sequence of machine instructions.

The compiler believes that their source code describes a program in an abstract machine, subject to the language's semantic rules.

The compiler is responsible for preserving the required observable behavior of valid programs.

The programmer is responsible for providing a valid program.

The disagreement is particularly entertaining when the programmer examines optimized assembly and concludes that the compiler has removed a check they considered essential.

The language standard would like to know whether the preceding operation was valid.

### Signed integer overflow

In ordinary C and C++, overflowing signed integer arithmetic generally invokes undefined behavior.

Unsigned arithmetic follows modular rules.

This is a distinction with significant optimization consequences.

The competitive programmer has selected `long long`.

The competitive programmer has subsequently selected `__int128`.

The competitive programmer is beginning to develop concerns about the constraints.

## XIX. Error Handling: Documented Disappointment

| Mechanism | Description |
|---|---|
| Error code | Something went wrong. Here is a number. |
| `errno` | Something went wrong. Consult the relevant administrative variable. |
| Exception | Normal control flow has been interrupted. |
| Checked exception | We have documented certain possible interruptions in advance. |
| Result type | The outcome is either success or a structured failure. |
| Optional type | The outcome may not exist. |
| Panic | The program has encountered a circumstance it is unwilling to handle normally. |
| Assertion | This must be true. |
| Contract | This operation has formal preconditions or postconditions. |
| Sentinel value | This particular otherwise representable value has been assigned additional meaning. |
| NaN | Floating-point arithmetic has produced a special non-numeric result. |
| Null | We have represented absence using a value that can itself cause problems. |

A robust program handles failures.

An exceptionally robust program handles failures that occur while handling failures.

An enterprise program logs the failure, retries it, wraps it in another exception, sends it to a monitoring system, and eventually returns HTTP 500.

## XX. Metaprogramming: The Program Has Started Writing Programs

| Mechanism | Description |
|---|---|
| C preprocessor | Your source code is text. We will modify the text. |
| C++ templates | Your types and values have become parameters to code generation. |
| Template metaprogramming | Compilation has become a computational environment. |
| Rust declarative macros | Source transformations have acquired pattern-matching rules. |
| Rust procedural macros | Your compiler has recruited additional Rust programs. |
| Lisp macros | Code is data. We have decided to take this seriously. |
| Python metaclasses | Class construction has become programmable. |
| Java reflection | Your program can investigate aspects of its own structure. |
| Java annotation processing | Compilation has acquired administrative document generation. |
| TypeScript type-level programming | The type checker has become an execution environment for elaborate computations. |
| Zig `comptime` | We have incorporated compile-time computation into the ordinary language. |
| Nim macros | The abstract syntax tree is available for reconsideration. |
| Code generation | We have written a program because writing the original program was becoming repetitive. |

Metaprogramming is an exceptionally powerful technique.

It allows programmers to eliminate repetition, generate specialized implementations, enforce abstractions, and move work from runtime to compile time.

It also allows a programmer to turn a twenty-line function into a reusable framework requiring several thousand lines of infrastructure.

The original function was never reused.

## XXI. Build Systems: Before the Program Can Exist

| Tool | Description |
|---|---|
| Make | Your build is a dependency graph with historically significant whitespace. |
| CMake | Your build system generates another build system. |
| Ninja | We would like the generated build system to stop having opinions and execute quickly. |
| Meson | Build configuration should be readable by human beings. |
| Autotools | We have developed a portable system for discovering which historical Unix features exist. |
| Bazel | Your build graph has acquired industrial-scale infrastructure. |
| Buck | Your build graph has acquired a different industrial-scale infrastructure. |
| Cargo | The language has brought a competent package manager and build tool. |
| Maven | Your build has become an XML document. |
| Gradle | Your build has become a program. |
| setuptools | Python packaging has accumulated historical obligations. |
| Poetry | Python dependency management has acquired literary branding. |
| uv | Python tooling would like to finish before you lose interest. |
| npm scripts | Your package metadata has acquired shell commands. |
| Webpack | Your frontend has become a graph of transformable modules. |
| Vite | Your development server would like to start this century. |
| esbuild | We have reconsidered how long JavaScript tooling should take. |

The programmer writes a program.

The build system determines how to compile the program.

The package manager determines which dependencies the build system can access.

The environment determines which tools the package manager can execute.

The continuous integration system determines whether any of these arrangements can be reproduced.

The programmer has modified one line.

## XXII. Programming Paradigms: Ideological Commitments

| Paradigm | Description |
|---|---|
| Imperative | Do this. Then do that. |
| Procedural | Put the instructions into reusable groups. |
| Object-oriented | The instructions belong to objects. |
| Functional | Describe the computation through functions and expressions. |
| Declarative | Describe the desired outcome. |
| Logic | Describe the relationships that must hold. |
| Constraint programming | Here are the restrictions. Find an acceptable reality. |
| Reactive | Something changed. Propagate the consequences. |
| Event-driven | Something happened. Find the appropriate handler. |
| Data-oriented | Organize the data according to how the machine actually processes it. |
| Aspect-oriented | This concern affects everything. We would prefer not to write it everywhere. |
| Generic | We would like this implementation to accommodate several types. |
| Concurrent | Several things are in progress. |
| Parallel | Several things are actually executing simultaneously. |
| Actor model | Every component has its own mailbox and administrative independence. |
| Stack-oriented | Put things on the stack. Take things off the stack. |
| Concatenative | Function composition has become juxtaposition. |

The most successful programming languages generally support several paradigms.

This allows programmers to select the most appropriate abstraction for a problem.

It also allows teams to disagree about the appropriate abstraction without changing languages.

## XXIII. Esoteric Languages: Open Hostility

| Language | Description |
|---|---|
| Brainfuck | We have reduced programming to eight instructions and increased suffering proportionally. |
| Malbolge | The language designer has expressed open hostility toward the programmer. |
| INTERCAL | We have reconsidered every reasonable programming convention. |
| Befunge | Your instruction pointer has discovered two-dimensional movement. |
| Whitespace | The source code is invisible. Your editor has become an adversary. |
| Piet | Your program is a painting. |
| LOLCODE | Programming language design has encountered internet culture. |
| Shakespeare | Your program is a theatrical production. |
| Chef | Your program is a recipe. |
| ArnoldC | Your program communicates through action-movie references. |
| Ook! | Brainfuck has acquired a primate-themed lexical representation. |
| Unlambda | We have removed several conveniences from functional programming. |
| GolfScript | Your program has been placed on a character budget. |
| Jelly | Code golf has acquired an extraordinarily dense vocabulary. |
| 05AB1E | The character budget has become an ideological commitment. |

Esoteric programming languages demonstrate that Turing completeness is not necessarily an indication of usability.

Given sufficient patience, many absurd computational systems can simulate general-purpose computation.

The programmer's patience is not included in the formal definition.

## XXIV. Assembly: No More Intermediaries

| Instruction or concept | Description |
|---|---|
| `mov` | Copy this thing to that place. |
| `lea` | Calculate an effective address. Potentially use it for arithmetic because the hardware allows it. |
| `add` | Addition. Finally. |
| `sub` | Addition's disappointed sibling. |
| `xor` | Bits disagreeing with one another. |
| `cmp` | Compare these values and update the relevant flags. |
| `test` | Perform a bitwise examination without retaining the ordinary result. |
| `jmp` | We are going elsewhere. |
| Conditional jump | We are going elsewhere, subject to the current flags. |
| `call` | We are going elsewhere and would like to return. |
| `ret` | We would like to return. |
| `push` | The stack has acquired another responsibility. |
| `pop` | The stack has relinquished a responsibility. |
| `nop` | Nothing. Deliberately. |
| `ud2` | An explicitly invalid x86 instruction. |
| SIMD | Several values have agreed to undergo the same operation simultaneously. |
| Calling convention | Please do not destroy the registers that someone else was relying on. |

Assembly programming removes many of the abstractions found in high-level languages.

The programmer can directly express machine-level operations.

This provides extraordinary control.

It also means that implementing a function to print an integer can become an afternoon.

### Instruction set architectures

| Architecture | Description |
|---|---|
| x86 | Several decades of backward compatibility have become silicon. |
| x86-64 | We have expanded the address space and acquired additional registers. The history remains. |
| AArch64 | A relatively clean architectural vocabulary with modern ambitions. |
| RISC-V | The instruction set has become an open standard with optional extensions. |
| MIPS | The architecture has become an educational institution. |
| PowerPC | RISC with substantial historical ambitions. |
| 6502 | Several registers and an extraordinary amount of ingenuity. |
| Z80 | Your retrocomputer has considerable historical significance. |
| 8051 | The embedded system has refused to retire. |
| AVR | Your microcontroller has acquired a generation of Arduino users. |

The distinction between RISC and CISC is fascinating.

It becomes considerably more complicated once you begin investigating how modern processors actually execute instructions.

The architectural instruction set is the interface.

The microarchitecture is where the manufacturer has hidden several decades of engineering.

## XXV. Language Runtimes: The Other Program

| Runtime | Description |
|---|---|
| CPython | Python's reference implementation, largely written in C. |
| JVM | Your bytecode has entered a managed computational environment. |
| CLR | Your managed code has entered a Microsoft-managed computational environment. |
| V8 | JavaScript has acquired an extremely ambitious optimization pipeline. |
| SpiderMonkey | JavaScript has acquired another extremely ambitious optimization pipeline. |
| JavaScriptCore | JavaScript has acquired an Apple-maintained optimization pipeline. |
| LuaJIT | Lua has developed remarkable performance ambitions. |
| BEAM | Lightweight processes, message passing, and the expectation that components will fail. |
| WebAssembly | A portable low-level instruction format with explicitly defined execution semantics. |
| WASI | WebAssembly would like standardized access to capabilities outside its computational environment. |
| GraalVM | Several languages have been invited into a common runtime infrastructure. |

A runtime can provide garbage collection, dynamic dispatch, exception handling, scheduling, optimization, and access to external services.

The programmer may never explicitly interact with most of these mechanisms.

Until something becomes slow.

Then the programmer becomes a runtime engineer against their original intentions.

## XXVI. Language Ecosystems: Dependency-Based Civilization

| Ecosystem | Description |
|---|---|
| PyPI | Someone has probably written a Python package for that. |
| npm | Someone has probably written a JavaScript package for that, depending on several other packages. |
| crates.io | Someone has probably written a Rust crate for that, with considerable documentation. |
| Maven Central | Your dependency has an organizational identity, an artifact identity, and a version. |
| NuGet | Your .NET application has acquired external administrative components. |
| RubyGems | Your Ruby application has acquired additional gems. |
| CPAN | Perl's package ecosystem has been doing this since before several competitors existed. |
| Hackage | Your mathematical abstractions have acquired a distribution mechanism. |
| Stackage | We have selected package versions that are supposed to coexist. |
| Conan | C++ dependencies have acquired package management. |
| vcpkg | C++ dependencies have acquired another package management arrangement. |
| Go modules | Dependency identities are associated with module paths and versions. |
| Zig packages | The build system has acquired dependency-management responsibilities. |

A modern programmer can construct an application using relatively little original code.

This is an extraordinary achievement in software reuse.

It also means that the application may depend on thousands of files written by hundreds of people whom the programmer has never met.

The programmer updates one dependency.

The ecosystem responds.

## XXVII. Syntax: The Least Important Thing Everyone Argues About

| Syntax decision | Description |
|---|---|
| Semicolons | This statement has concluded. |
| Automatic semicolon insertion | The language has inferred where the statement concluded. |
| Curly braces | This block has defined boundaries. |
| Significant indentation | The boundaries have become a formatting obligation. |
| `begin` / `end` | The boundaries have been documented in English. |
| Parentheses | The boundaries have become recursive. |
| Prefix notation | The operation announces itself before its operands. |
| Infix notation | The operation sits between its operands, subject to precedence rules. |
| Postfix notation | The operation arrives after the operands have assembled. |
| Pattern matching | The value must satisfy one of several structural descriptions. |
| Operator precedence | The language has selected an interpretation of your missing parentheses. |
| Operator associativity | The language has selected an interpretation of your other missing parentheses. |

Programming language syntax is an interface between human thought and formal computation.

It is important.

It is not generally as important as memory semantics, type-system expressiveness, runtime behavior, tooling, or ecosystem quality.

Nevertheless, a discussion about tabs and spaces can outlive the project in which the disagreement originated.

## XXVIII. Programming Language Diagnostics: Preliminary Judgment

The next installment will examine compilers in considerably greater detail.

For now, consider their primary methods of communicating with programmers.

| Diagnostic | Translation |
|---|---|
| Syntax error | Your statement is not grammatically acceptable. |
| Type mismatch | These things are not compatible under the applicable rules. |
| Undeclared identifier | Who? |
| Ambiguous overload | Several interpretations are plausible. Please make a decision. |
| Undefined reference | You promised that this thing existed. |
| Multiple definition | Several people have claimed responsibility for the same thing. |
| Unreachable code | Why did you write this? |
| Unused variable | Why did you declare this? |
| Deprecated feature | Please stop doing this. Eventually. |
| Internal compiler error | We have encountered a problem on our side of the arrangement. |
| Segmentation fault | Your program's interpretation of memory has been rejected. |
| Stack overflow | Your recursive ambitions have exceeded the available accommodation. |
| Out of memory | Your computational ambitions have exceeded the available resources. |
| Assertion failed | Your program has discovered that one of its fundamental beliefs is incorrect. |

The most comforting diagnostic is a compilation error.

The compiler has discovered a problem before the program has had an opportunity to introduce that problem to the outside world.

The most concerning diagnostic is sometimes no diagnostic at all.

## XXIX. Programming Language Communities: Tribal Identity

| Community | Recurring position |
|---|---|
| C | Abstraction has a cost. |
| C++ | Our abstractions can have zero additional runtime cost. |
| Rust | Memory safety should not require sacrificing low-level control. |
| Python | Developer time is valuable. |
| Java | Maintainability at enterprise scale is valuable. |
| Go | Simplicity is valuable. |
| Haskell | Mathematical correctness is valuable. |
| JavaScript | Being able to run the application everywhere is valuable. |
| Lisp | Your language should allow you to extend the language. |
| Zig | Explicit control and predictable behavior are valuable. |
| Fortran | The simulation has finished. |
| COBOL | The transaction has cleared. |
| Assembly | I know exactly which instruction caused the problem. |
| Competitive programmers | It passed in 0.93 seconds. |

Each community has identified a legitimate engineering concern.

Each community has occasionally mistaken its preferred concern for the only legitimate engineering concern.

Programming language discourse is therefore a recurring debate between people optimizing different objective functions.

The arguments rarely specify the objective functions.

## XXX. The Fundamental Laws of Programming Languages

**First law:** Every programming language makes certain problems easier by making certain other problems someone else's responsibility.

**Second law:** A language's simplicity is not necessarily proportional to the simplicity of programs written in it.

**Third law:** Static typing moves certain failures earlier. It does not eliminate the possibility of failure.

**Fourth law:** Dynamic typing does not mean the absence of types. It means the administrative arrangements are different.

**Fifth law:** Garbage collection does not eliminate memory-management problems. It changes their nature.

**Sixth law:** Zero-cost abstraction does not imply zero-cost compilation, zero-cost comprehension, or zero-cost debugging.

**Seventh law:** Every sufficiently powerful type system eventually becomes a programming language of its own.

**Eighth law:** Every sufficiently ambitious macro system eventually becomes a compiler construction exercise.

**Ninth law:** A language feature that eliminates boilerplate will eventually be used to construct a framework that introduces different boilerplate.

**Tenth law:** The more configurable the formatter, the longer the formatting discussion.

**Eleventh law:** A program that compiles is a program that compiles.

**Twelfth law:** A program that passes its tests is a program that passes its tests.

**Thirteenth law:** The absence of observed undefined behavior does not establish the absence of undefined behavior.

**Fourteenth law:** Backward compatibility is the process by which historical decisions become contemporary obligations.

**Fifteenth law:** The programmer's mental model is not part of the language specification.

**Sixteenth law:** A benchmark measures a particular workload under particular conditions. The internet will interpret it as a universal ranking.

**Seventeenth law:** Every programming language is fast enough for something and too slow for something else.

**Eighteenth law:** The best language for a task depends on the task. This will not prevent someone from recommending Rust.

**Nineteenth law:** Every sufficiently experienced programmer eventually learns to appreciate a feature they previously considered unnecessary.

**Twentieth law:** Every sufficiently experienced programmer eventually encounters a feature they wish had never been invented.

**Twenty-first law:** The language you know best is frequently the language whose flaws you can describe most precisely.

**Twenty-second law:** The programmer is capable of producing incorrect software in any Turing-complete language.

---

Humanity has developed programming languages capable of expressing complex mathematical structures, verifying sophisticated properties at compile time, automatically managing memory, generating specialized machine code, and coordinating enormous distributed computational systems.

We have developed type systems, ownership models, formal semantics, optimizing runtimes, and decades of software engineering methodology.

And yet, somewhere, a USACO Platinum contestant has written an asymptotically optimal algorithm using a carefully constructed data structure, custom memory allocation, and several sophisticated mathematical observations.

The submission receives:

```text
Wrong Answer
```

The loop should have started at one.

*Silicon. Instructed. Incorrectly.*
