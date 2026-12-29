# Creational patterns

Creational patterns decide who builds a value, how much the caller must know about its concrete kind, and how many instances may exist. Reach for one only when construction itself has become a source of coupling, duplication or rigidity. When a plain constructor call or a literal still reads clearly, it is the right answer. Detection signals below describe structure (who calls what, who depends on whom), never identifier names.

## Factory Method

**Intent.** Move the decision of which concrete variant to produce into one overridable step, so the code that uses the product depends only on its abstract contract.
**Problem.** A routine does its real work on a product, but the exact kind of product varies by context. Hard-wiring the concrete type means every new variant forces edits in that routine.
**Detection signals.** A base type with a step that returns an abstract product and is called by a template of surrounding logic, while subclasses (or injected functions) each override only that step. Equivalently: a single function whose body is a branch on a kind or tag and returns different types that all satisfy the same interface, called from many sites that never touch the concrete types. The concrete product types are imported only by the producing module, never by its callers.
**Use when.** At least two real variants exist today or are firmly scheduled; callers should stay unaware of the concrete type; the variation point is one step inside a larger fixed flow; plugin authors must supply their own product without editing the host.
**Do not use when.** Only one variant exists and no second is planned; the branch is trivial and used once; subclassing solely to vary one construction call inflates the type hierarchy. If whole families of mutually compatible products must vary together, an Abstract Factory fits better.
**Non-OOP equivalent.** Pass a constructor function as an argument (`process(make_item)`), or keep a lookup table from a tag to a function (`registry[kind](config)`). In languages with sum types, a single `match` over a tagged variant returns the right value. No class hierarchy is needed because the function is the creator.
**Related.** Abstract Factory groups several factory steps into one family. Template Method is the skeleton in which the factory step usually sits. Prototype produces the variant by copying rather than constructing. Builder is about assembling one complex product in stages, not choosing its kind.

## Abstract Factory

**Intent.** Offer one interface that creates a whole family of related products, so a consumer can be switched between families without ever naming a concrete type.
**Problem.** Several products must be mutually consistent (for example widgets of one visual theme, or storage clients of one vendor). Mixing members from different families produces bugs, and the choice of family is scattered through the code.
**Detection signals.** An interface with several creation operations, each returning a different abstract product, plus two or more implementations that each return a matched set. Consumers receive that one object (or record of functions) and call its creation operations, never a constructor. A single composition root picks the implementation once, typically from configuration or the environment. Products of the same family reference each other's concrete details internally.
**Use when.** Two or more product kinds must stay consistent with each other; the whole family swaps based on platform, vendor, tenant or test mode; consumers must be unable to mix families by accident.
**Do not use when.** Only one product kind varies (use a Factory Method or a plain function). Families are not truly coupled, so the extra interface is ceremony. Adding a new product kind later would force edits to every family, which is the pattern's known weak spot.
**Non-OOP equivalent.** A record or module of functions: `theme = {make_button, make_dialog, make_menu}`, with one record per family chosen at startup and passed down. In dependency-injection setups this is one container binding per family. In Go or Rust, a struct of closures or a trait implemented by a family type does the same job.
**Related.** Each operation is often a Factory Method. Prototype-based factories hold exemplars and clone them. A Facade can hide a family from clients too, but it simplifies use, whereas this pattern controls creation. Singleton is often how the chosen family object is made globally reachable, which has costs of its own.

## Builder

**Intent.** Separate the step-by-step assembly of a complex value from its final representation, so the same sequence of steps can yield different results and optional parts stay readable.
**Problem.** A value has many optional or interdependent parts. Constructors with long positional parameter lists, or telescoping overloads, become unreadable, and half-initialized values leak into the program.
**Detection signals.** A constructor or factory taking many parameters, most defaulted or null, with call sites passing long runs of literals. A helper that accumulates settings through repeated calls and ends with a finishing call that validates and returns the immutable result. Code that creates an object and then calls a long series of setters before it becomes usable (a sign of temporal coupling). A separate director routine that replays a fixed sequence of steps against interchangeable assemblers.
**Use when.** Construction takes many optional parts; the result should be immutable once built; validation must run across fields before the value exists; the same assembly script must produce different output forms.
**Do not use when.** The value has a few required fields; named arguments or a literal already read fine; a builder merely duplicates every field of the target type and adds nothing beyond ceremony; the language lacks any way to enforce that building is finished before use, making the pattern misleading.
**Non-OOP equivalent.** Named or keyword arguments with defaults; a plain record literal with spreads (`{...defaults, ...overrides}`); a pipeline of pure functions each returning an updated copy (`config |> with_port(80) |> with_tls(true) |> validate`); or a data description (a declarative map) handed to one `build(spec)` function.
**Related.** Abstract Factory returns a family immediately, while Builder returns one product after several steps. Composite trees are frequently assembled by a builder. Fluent interfaces are a syntactic style of builder, not a different pattern.

## Prototype

**Intent.** Create new values by copying an existing, already configured one, instead of constructing from scratch.
**Problem.** Building a value is expensive or requires reconstructing its internal state, or the code needs copies of something whose concrete type it does not know.
**Detection signals.** A copy operation exposed on a common interface, used by code that holds only the abstract type. A registry or cache mapping keys to ready-made exemplars from which callers take duplicates and tweak a field or two. Repeated blocks that rebuild a nearly identical value field by field with small differences. Code that deep-copies a configured template before each use.
**Use when.** Copying is cheaper than building; configuration of a template is complex and variants differ slightly; the concrete type is unknown at the call site; many subclasses differ only in initial state.
**Do not use when.** Values hold references to external resources (sockets, handles, locks) that cannot be duplicated safely; the graph has cycles or shared substructure that make deep copy error-prone; the type is small and a literal is clearer; the language gives cheap immutable updates already.
**Non-OOP equivalent.** With immutable data, "copy and change" is the default: `new_value = {...template, color: "red"}`. Persistent data structures share structure and make this cheap. In procedural code it is a `memcpy` or struct assignment, followed by field edits. Data-oriented designs clone a row or an entity template into a table.
**Related.** Factory Method builds by subclass override, Prototype by cloning. Abstract Factory can be implemented with prototypes. Memento also copies state, but to restore it later rather than to mint new values.

## Singleton

**Intent.** Guarantee that exactly one instance of a type exists for the whole process and give every part of the program a way to reach it.
**Problem.** A resource is inherently unique (a hardware handle, a process-wide registry, a connection budget), and having two instances would corrupt state or break an invariant.
**Detection signals.** A type with a private constructor and a static accessor that lazily creates and caches the sole instance. A module-level variable initialized on first access and read from many unrelated files. Call sites that reach for a global accessor instead of receiving the dependency through parameters, so the dependency graph shows many arrows into one node from layers that should not know each other. Locks or once-guards around initialization.
**Use when.** The uniqueness is a real invariant of the domain or platform, not a convenience; the instance is stateless or effectively immutable after startup; the access point is read-only configuration or a thin wrapper over an inherently shared resource.
**Do not use when.** The only motive is "everyone needs it", which is hidden global state: any code can change it, and behavior depends on call order. It damages testability, because tests share the instance, cannot substitute a fake, and leak state between cases or block parallel runs. It hides dependencies, since a signature no longer shows what a function needs. It complicates concurrency and lifecycle (initialization order, teardown). Prefer creating one instance at the composition root and passing it explicitly.
**Non-OOP equivalent.** A module is already a singleton in most languages: top-level values are initialized once on first import. Functional code instead passes the shared thing as an argument or reader environment, and effect systems provide it through a scoped context. In C, a file-static variable with accessor functions plays this role, with the same global-state hazards.
**Related.** Dependency injection with a singleton lifetime scope gives one instance without a global accessor, which is the safer form. Abstract Factory and Facade objects are frequently made singletons. Flyweight shares many instances by key, whereas Singleton permits exactly one.
