# Structural patterns

Structural patterns describe how types and modules are composed into larger arrangements: what wraps what, what shares what, and which side knows about which. They are mostly about controlling coupling at a seam. Detection signals describe wiring (who holds a reference to whom, which interface is implemented, which calls are forwarded), never identifier names.

## Adapter

**Intent.** Make a component with an incompatible interface usable through the interface the caller expects, without changing either side.
**Problem.** Code expects one contract, but the available component (a third-party library, a legacy module, a remote service) offers another with different names, shapes or units.
**Detection signals.** A small type or function that implements interface A, holds a reference to something of foreign type B, and whose every method body translates arguments, calls B, and translates the result back, with no business logic of its own. Mapping code between two data shapes at a module boundary. Imports of a vendor package confined to one file while the rest of the code depends on an internal interface.
**Use when.** You must reuse a component you cannot or should not modify; you want to isolate a vendor or legacy dependency behind a contract you control; two subsystems evolved separately and must now cooperate.
**Do not use when.** You own both sides and can simply align them; the adaptation hides large semantic differences (a thin wrapper cannot reconcile different consistency or error models); layers of adapters stack up and obscure what actually runs.
**Non-OOP equivalent.** A plain translating function (`from_vendor(resp) -> Domain`) or a wrapper function with the expected signature that calls the foreign one. In typed functional code, a mapping between two record types, or a function-valued port implemented by a lambda. In C, a shim function that matches a callback signature.
**Related.** Facade defines a new simpler interface over many parts, while Adapter fits one part to an existing interface. Decorator keeps the interface and adds behavior; Adapter changes the interface. Proxy keeps the same interface and controls access. Hexagonal architecture uses adapters as its outer ring.

## Bridge

**Intent.** Split a concept into two independent dimensions, an abstraction and an implementation, so each can vary without multiplying types.
**Problem.** Two orthogonal axes of variation (for example shape kinds and rendering back ends) would require one subclass per combination if modeled as a single hierarchy, producing a combinatorial explosion.
**Detection signals.** A type that holds a reference to an interface and delegates the platform-specific part of its work to it, while a refinement of that type varies the higher-level logic. Two parallel hierarchies where one side owns a field typed by the root of the other. A class tree whose names are cross-products of two adjectives, duplicated across siblings. The delegate interface is narrower and more primitive than the public API of the holder.
**Use when.** Both dimensions are expected to grow; you want to switch the implementation at runtime or per environment; you must avoid binding an abstraction permanently to a platform.
**Do not use when.** Only one dimension actually varies; the split is speculative and each side has a single implementation; a simple strategy argument would do the job.
**Non-OOP equivalent.** Higher-level functions parameterized by a record of primitive operations: `draw_chart(data, backend)` where `backend` is `{line, fill, text}`. Cross-platform C code does this with a table of function pointers per platform. Data-oriented code selects the back end by a tag in a table.
**Related.** Adapter reconciles existing mismatched interfaces after the fact, whereas Bridge is planned up front. Strategy is the same delegation, but swaps an algorithm, not a platform layer. Abstract Factory often creates the implementation side.

## Composite

**Intent.** Treat individual items and groups of items uniformly, by arranging them in a tree whose nodes share one interface.
**Problem.** Clients must handle both single elements and nested collections of them, and branching on "is this a leaf or a group" spreads through the code.
**Detection signals.** A type whose instances hold a collection of the same interface the type implements, and which implements each operation by forwarding it to every child and combining results. Recursive functions over a self-referential data type. Client code that calls one operation on a root and never inspects what lies beneath. Tree structures (menus, file systems, org charts, expression trees, UI hierarchies, bills of materials) with a shared operation such as total, render or validate.
**Use when.** The domain is genuinely hierarchical; operations make sense for both a leaf and an aggregate; clients should ignore the difference.
**Do not use when.** The data is flat; leaf and group behaviors diverge so much that the common interface contains many methods that do nothing or throw for one side; the tree is deep enough that naive recursion risks stack or performance trouble.
**Non-OOP equivalent.** A recursive algebraic data type (`Node = Leaf(v) | Branch([Node])`) with a fold or recursive function, or a tree of plain maps walked by a generic traversal. Filesystem-style code uses nested records and a recursive walker. A flat array with parent indices handles very large trees in data-oriented designs.
**Related.** Iterator and Visitor are the usual ways to traverse a composite. Decorator has the same recursive shape but with a single child. Flyweight can share leaves. Builder often constructs the tree.

## Decorator

**Intent.** Add behavior to something by wrapping it in another thing with the same interface, stacking layers at runtime instead of subclassing.
**Problem.** Optional, combinable extras (logging, caching, compression, retries, authorization) would require a subclass for every combination, and inheritance fixes the choice at compile time.
**Detection signals.** A type that implements interface X and holds exactly one reference to another X, forwarding most calls to it while adding work before or after. Construction sites that nest wrappers (`A(B(C(core)))`). Cross-cutting behavior that appears as layers around a core call, with order that matters. Middleware lists in which each element receives the next handler.
**Use when.** Extras are optional and combinable; behavior should be added or removed per instance or per environment; you cannot or should not modify the wrapped component.
**Do not use when.** The wrapped interface is large, making each wrapper repeat dozens of forwarding methods; callers rely on the concrete type (identity checks break through wrappers); order of layers becomes hard to reason about; a single conditional inside the component would do.
**Non-OOP equivalent.** Function composition and higher-order functions: `with_retry(with_logging(handler))`. In Python this is a decorator on a function; in Clojure or Express-style stacks it is middleware `(next) => (req) => ...`. Pipelines of transformations in functional languages are the same idea.
**Related.** Proxy has the same shape but controls access to the object rather than extending its function. Adapter changes the interface. Chain of Responsibility passes along a chain but may stop it; a decorator always delegates. Strategy replaces behavior instead of layering it.

## Facade

**Intent.** Present one simple, task-oriented entry point over a complicated set of collaborating parts.
**Problem.** Clients must orchestrate many subsystem objects in the right order to accomplish a common task, coupling them to internals and duplicating the choreography.
**Detection signals.** A module whose public functions each call several lower-level modules in a fixed sequence, and which holds little state of its own. Many callers in different places repeating the same three-to-six step recipe against the same subsystem. A narrow entry file that re-exports or wraps a large internal folder; dependency arrows from outside enter only through it. Package boundaries where only one file is imported by outsiders.
**Use when.** A subsystem is powerful but awkward; most clients need only a handful of common operations; you want a clear dependency boundary between layers or libraries.
**Do not use when.** It turns into a catch-all that accumulates unrelated responsibilities; it blocks access to features that advanced clients legitimately need; the subsystem is already simple. Beware a facade that merely renames each underlying call without simplifying anything.
**Non-OOP equivalent.** A module with a few public functions that compose private ones (an application-service function, a script entry point, an index file exporting a curated API). In functional code it is a composed function: `place_order = validate >> reserve >> charge >> confirm`. In C it is a public header over several private translation units.
**Related.** Adapter fits an interface, Facade simplifies one. Mediator also sits in the middle but coordinates peers who talk back through it; a facade is one-directional. Service Layer is a Facade at the application boundary. Singleton is a common (often unnecessary) way to expose a facade.

## Flyweight

**Intent.** Reduce memory by sharing the immutable, repeated part of many fine-grained values, keeping only the varying part per use.
**Problem.** A program holds a huge number of similar values, and most of each value's data is identical across them, causing memory pressure.
**Detection signals.** A cache or pool keyed by the identifying data, from which creation requests return a shared instance instead of a new one. Two kinds of fields separated on purpose: shared, read-only state stored once, and small per-use state (position, count) passed in at call time or stored externally. A profile showing millions of near-duplicate instances; interning of strings or tiles; sprite or glyph tables referenced by index.
**Use when.** Memory is measured to be a real constraint; instance count is very large; most state can be made immutable and shared; the per-use state is cheap to supply separately.
**Do not use when.** There is no measured memory problem; objects differ in most of their data; the sharing forces awkward plumbing of extrinsic state through every call; mutation of shared state would leak between users. Premature use trades clarity for a saving nobody needed.
**Non-OOP equivalent.** Interning and lookup tables: an array of shared records plus small integer indices (`tile_id`) in the large collection. Data-oriented design splits hot and cold data into separate arrays. Immutable persistent data and string interning share structure automatically. Enumerations replace many identical small values.
**Related.** Singleton permits one instance, Flyweight one per distinct key. Composite leaves are frequent flyweights. Factory Method or a registry is typically the gatekeeper that hands out shared instances. Prototype copies instead of sharing.

## Proxy

**Intent.** Stand in for another component behind the same interface, in order to control access to it, defer its cost, or add a concern around the call.
**Problem.** Direct access is undesirable: the real thing is expensive to create, lives in another process, needs permission checks, or must be tracked, yet callers should not change.
**Detection signals.** A type implementing the same interface as a real subject, holding a reference (or the means to obtain one lazily), and deciding per call whether, when and how to forward. Lazy creation of the subject at first use; checks of caller rights before forwarding; a local stand-in that serializes calls over a network; cache lookups ahead of a slow call; counting or logging of invocations without altering results. Callers depend on the interface only.
**Use when.** Creation or loading should be deferred (virtual); the subject is remote and location must be hidden (remote); access must be controlled (protection); results are cacheable or calls need metering (caching, smart reference).
**Do not use when.** The indirection hides important latency or failure modes from callers, as a remote stub that pretends calls are local does; the added layer duplicates what the platform already offers; a plain function with a cache is enough.
**Non-OOP equivalent.** A wrapper function with identical signature that checks, memoizes or defers before delegating (`memoize(fetch)`); lazy values and thunks (`lazy(() => load())`); generated client stubs in RPC systems; module-level guards in procedural code.
**Related.** Decorator wraps for added behavior, Proxy for controlled access; the mechanics are alike and the intent differs. Adapter changes the interface. Facade simplifies a subsystem. Chain of Responsibility and middleware are multi-link versions of the same forwarding shape.
