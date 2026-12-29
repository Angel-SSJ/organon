# Behavioral patterns

Behavioral patterns govern how work and responsibility are distributed among components at runtime: who decides, who is notified, how algorithms are swapped, and how requests travel. Most of them exist to replace a branch, a hard-coded call or a tangle of references with a more flexible link. Detection signals describe call structure and who holds what, never identifier names.

## Chain of Responsibility

**Intent.** Pass a request along an ordered series of handlers until one of them deals with it, so the sender does not need to know which handler acts.
**Problem.** Several candidates might process a request, the right one depends on runtime data, and a central routine with a long branch would be rigid and know about every handler.
**Detection signals.** Handlers that share an interface and each hold a reference to the next one (or live in an ordered list), each either handling the input or invoking the successor. A loop that tries each element until one returns "handled". Validation, approval or filtering steps assembled in an order that can be reconfigured. Early-exit logic in each step.
**Use when.** The handler set or order must be configurable; more than one handler may qualify and the first match (or all in turn) should act; senders must stay ignorant of receivers.
**Do not use when.** Every request must be handled and no default exists, so requests silently fall off the end; the order is fixed and short, where a plain sequence of calls is easier to read; debugging a long dynamic chain would be painful.
**Non-OOP equivalent.** A list of functions folded over the request, stopping at the first non-empty result (`first_some(handlers, request)`). Middleware stacks and route tables in web frameworks. In Erlang-style code, a series of pattern-matching clauses falls through to the next.
**Related.** Decorator wraps and always delegates, while a chain may stop. Command can be the unit being routed. Mediator centralizes routing instead of chaining it. Observer notifies every listener, while a chain typically stops at one.

## Command

**Intent.** Represent a request as a first-class value, with everything needed to perform it, so it can be queued, logged, retried, undone or sent elsewhere.
**Problem.** The code that triggers an action should not be bound to the code that performs it, and the action needs a lifecycle of its own (delay, history, transport).
**Detection signals.** Small types or records that package an operation with its arguments and expose one execution entry point, produced by one part of the code and run by another. A queue, history list or outbox that stores such records. Undo stacks that keep inverse operations. Menu items, buttons or API endpoints dispatching to uniform handlers instead of calling business code directly.
**Use when.** Operations must be scheduled, persisted, replayed, audited or undone; invokers and receivers should be decoupled; operations need parameterization or composition into macros.
**Do not use when.** A direct call is enough; wrapping every method call in a record only adds indirection; undo is required but operations cannot be reversed cleanly and state snapshots would be better.
**Non-OOP equivalent.** A closure or function value (`() => do_work(args)`), or plain data describing the action (`{type: "transfer", from, to, amount}`) interpreted by a handler function. Job queues, redux-style actions and message payloads are this idea. Event logs store commands as rows.
**Related.** Strategy swaps how one thing is computed; Command encapsulates a whole request. Memento stores state for undo, Command can store the inverse operation instead. Chain of Responsibility routes commands. Event Sourcing persists events, a close cousin recorded after the fact.

## Interpreter

**Intent.** Define a grammar for a small language together with a way to evaluate sentences of it, by mapping each rule to a node that knows how to compute itself.
**Problem.** A recurring family of problems is best expressed in a mini-language (rules, filters, formulas, queries), and ad hoc string handling would be brittle.
**Detection signals.** A tree of nodes, each representing a grammar rule, with an evaluation entry point that recursively evaluates its children against a shared context. A parser that produces such a tree from text or from a builder API. A large switch over token or operator kinds that reads input and computes a result. Rule engines, expression evaluators, query filters configured by users.
**Use when.** The language is small and stable; sentences are supplied at runtime by configuration or users; performance is not critical; a declarative form is clearer than code.
**Do not use when.** The grammar is large or evolving (use a parser generator or an existing embedded language instead); speed matters (interpreting trees is slow compared to compiled forms); evaluating user input would open an injection hole without sandboxing; a lookup table solves it.
**Non-OOP equivalent.** An algebraic data type for the syntax tree and a recursive `eval(expr, env)` function with a pattern match per node; this is the natural form in functional languages. Stack machines and bytecode loops are the procedural variant. Data-driven rule tables evaluated by one routine also fit.
**Related.** Composite supplies the tree structure of the grammar. Visitor separates operations (evaluate, print, optimize) from the node types. Iterator walks the tokens. Flyweight can share terminal symbols.

## Iterator

**Intent.** Provide a uniform way to walk the elements of a collection one at a time without exposing how the collection is stored.
**Problem.** Clients need to traverse a structure (list, tree, graph, paged API) and should not depend on its internal layout, nor should each traversal strategy bloat the collection itself.
**Detection signals.** A cursor with operations to advance and to test for exhaustion (or a generator that yields), separate from the collection it reads from. Client loops that work against the same interface across different containers. Hand-written index or pointer manipulation repeated at many call sites for a nested structure. Lazy or paged sequences that fetch more on demand.
**Use when.** The container has a complex layout; several traversal orders are needed; the sequence is large or infinite and must be consumed lazily; code should work over many collection types.
**Do not use when.** The language's built-in loop already covers it; an explicit iterator class for a plain array adds nothing; the collection must be mutated during traversal in ways the iterator cannot tolerate.
**Non-OOP equivalent.** Generators and lazy sequences (`yield`), streams, and the map/filter/fold vocabulary. Channels in Go, lazy lists in Haskell, and generators in Python are native forms. Procedural code uses a cursor struct with `next(cursor)` returning a status.
**Related.** Composite is the structure often traversed. Visitor performs an operation during traversal. Memento can snapshot an iterator position. Observer delivers items by push, Iterator by pull.

## Mediator

**Intent.** Route interactions among a group of components through one coordinator, so the components no longer reference each other directly.
**Problem.** Peers that call each other form a dense web of dependencies, which makes each hard to reuse, test or change in isolation.
**Detection signals.** A central type that holds references to many peers and contains the rules for what happens when any of them changes, while the peers hold only a reference to the coordinator and notify it. A dependency graph with many peer-to-peer edges collapsing into a star after refactoring. Form or dialog logic that enables, hides or updates widgets based on others. Chat rooms, air-traffic style controllers, workflow coordinators.
**Use when.** Many components interact in intricate but well-defined ways; reuse of components is blocked by their mutual references; interaction rules change more often than the components do.
**Do not use when.** There are only two collaborators; the coordinator risks becoming a god object that knows everything; a simple event notification would do and keep the logic distributed.
**Non-OOP equivalent.** A single update or reducer function that takes the whole state plus an event and returns the next state (`state' = reduce(state, event)`), or a message bus with a central router. Actor systems use a supervisor or coordinator process. In procedural code, a main loop with a dispatch table.
**Related.** Observer provides one-to-many broadcast without central rules; Mediator holds the rules. Facade simplifies access in one direction. Command and Chain of Responsibility are often used to carry messages through a mediator. Event-driven architectures apply the idea at system scale.

## Memento

**Intent.** Capture a snapshot of a value's internal state, without breaking its encapsulation, so it can be restored later.
**Problem.** Features such as undo, rollback or checkpoints need prior states, but exposing internals to an external saver would break encapsulation and couple everyone to the layout.
**Detection signals.** An opaque snapshot value produced by the owner of the state and later passed back to it to restore; a history stack of such snapshots held by another party that cannot read them. Code that copies many fields before a risky operation and writes them back on failure. Editors with undo, transactions with savepoints, game saves.
**Use when.** Undo, redo, checkpointing or speculative execution with rollback is required; direct access to state would violate encapsulation; snapshots are reasonably small.
**Do not use when.** State is large and snapshots are frequent (memory cost explodes; consider storing deltas or the inverse command); the state is already immutable so every previous version is a free snapshot; external resources cannot be rolled back by restoring memory.
**Non-OOP equivalent.** With immutable values, keep the old version: `history.push(state)`. Persistent data structures make this cheap through structural sharing. Event sourcing replays events to rebuild state. Procedurally, a struct copy saved to a stack is enough.
**Related.** Command can store inverse operations instead of full state. Prototype also copies but creates new live values. Iterator can use a memento to remember its position. Event Sourcing is the system-level cousin.

## Observer

**Intent.** Let a source announce changes to a set of dependents that register interest, without knowing who they are or what they do.
**Problem.** When one thing changes, other parts must react, but hard-coding calls to them couples the source to each of them and prevents adding or removing reactions without editing it.
**Detection signals.** A source that keeps a list of callbacks or listener references and loops over it when something changes; subscribe and unsubscribe operations; the source's imports do not include any of its listeners. Listeners that read the new state or receive it as an argument. Subscription leaks (listeners never removed) and cascading updates are typical symptoms. UI bindings, domain events, signal and slot wiring.
**Use when.** One change must drive several independent reactions; the set of reactors varies at runtime or across features; the source should stay unaware of consumers.
**Do not use when.** The reaction order matters and must be explicit; updates cascade unpredictably through chains of listeners; a single known collaborator needs notifying, where a direct call is clearer; unsubscription is not managed and leaks memory.
**Non-OOP equivalent.** A list of callbacks (`for cb in subscribers: cb(event)`); an event emitter or signal; reactive streams (`stream.map(...).subscribe(...)`); a pub/sub topic; spreadsheet-like dataflow where derived values recompute from inputs. In procedural C, an array of function pointers plus a context pointer.
**Related.** Mediator centralizes the rules, Observer broadcasts. Publish-subscribe adds a broker between source and listeners, decoupling them further and across processes. Command can be the payload. Iterator is the pull-based dual.

## State

**Intent.** Let a value change its behavior when its internal state changes, by delegating to a separate piece of logic per state instead of branching on a flag.
**Problem.** Behavior depends on a mode, and every operation contains the same growing conditional over that mode, with transitions scattered and easy to get wrong.
**Detection signals.** The same switch or if-chain on a status field repeated across several methods. A set of types sharing an interface, each implementing the operations for one mode, plus a context that holds a reference to the current one and swaps it on transition. Transition code where handlers assign the next state. Illegal combinations guarded by ad hoc checks.
**Use when.** There are several modes with distinct behavior; transitions follow clear rules; the conditionals over the state are duplicated and growing; you want illegal transitions to be impossible.
**Do not use when.** There are two or three states with trivial differences; the state changes only data, not behavior; a table-driven machine is clearer than many small types.
**Non-OOP equivalent.** A transition table or function: `next = transitions[(state, event)]`; a tagged union with a pattern match per event (`match (state, event)`); a finite state machine library; typestate encodings that make illegal transitions fail to compile. Parsers and protocol handlers are written this way in C.
**Related.** Strategy has the same shape, but the client picks the strategy, whereas states switch themselves. Command can trigger transitions. Memento can store states for rollback. Saga is a state machine across services.

## Strategy

**Intent.** Make a family of interchangeable algorithms explicit, so the code that needs one can be given any of them.
**Problem.** A routine contains several ways to do a step (sorting rule, pricing, routing, compression), selected by a branch, and each new way means editing a tested routine.
**Detection signals.** A conditional that chooses among alternatives for the same step based on a type, option or flag, with similar signatures in each branch. An interface with one operation and several implementations, passed in or held as a field and called by a context that does not care which. Configuration that selects the algorithm. Copies of near-identical functions differing in one inner step.
**Use when.** Multiple algorithms serve the same purpose; the choice depends on context or configuration; tests need to substitute a deterministic variant; algorithm code should be isolated from its consumer.
**Do not use when.** Only one algorithm exists or the variants rarely change; the parameters are so different that no common interface fits; a simple flag or an enum suffices; clients must understand the differences anyway to pick one.
**Non-OOP equivalent.** A function parameter: `sort(items, compare)`, `price(order, discount_rule)`. Higher-order functions and closures are the native form, and the strategy is simply a first-class function or a table of them keyed by name. C uses function pointers, as in `qsort`.
**Related.** State looks identical but transitions internally. Template Method varies steps by inheritance, Strategy by composition. Command wraps a request, Strategy an algorithm. Decorator adds layers, Strategy substitutes.

## Template Method

**Intent.** Fix the skeleton of an algorithm in one place and let specific steps be filled in by variants.
**Problem.** Several procedures follow the same sequence of steps and differ only in a few of them, leading to copied code that drifts apart.
**Detection signals.** A base routine that calls a series of overridable steps in a fixed order, with subclasses overriding some steps and none overriding the routine itself. Near-duplicate functions with the same outline and differing inner blocks. Hooks with empty default bodies that are called at defined moments. Framework lifecycles (setup, run, teardown) that user code fills in.
**Use when.** The order of steps is invariant; variation is limited to a few identifiable steps; you want to enforce the sequence across all variants; framework authors need extension points.
**Do not use when.** Variants need to differ in the structure itself, not just the steps; the inheritance coupling is unwanted (a subclass is tied to the base's internals); composition could pass the steps in and avoid subclassing.
**Non-OOP equivalent.** A higher-order function that takes the varying steps as arguments: `run_job(setup, execute, cleanup)`; a record of hook functions with defaults; a pipeline definition listing stages. Context managers and bracket patterns (`with_resource(use)`) are the same skeleton with a guaranteed cleanup.
**Related.** Strategy replaces whole algorithms through composition, Template Method varies parts through inheritance. Factory Method is often one step of a template. Hook-style extension points in a Microkernel plugin system follow this shape.

## Visitor

**Intent.** Add new operations over a stable family of node types without editing those types, by moving each operation into its own unit that is applied to every node.
**Problem.** A structure of many different node kinds needs several unrelated operations (export, validate, price, render), and putting all of them into the node types would clutter them and force edits on every new operation.
**Detection signals.** Nodes expose a single accept operation that calls back into a visitor with the node's own concrete type (double dispatch); the visitor interface has one method per node kind. Alternatively, large type-switches or instance checks repeated across several operations over the same node family. Operations that traverse a tree and treat each node kind differently, collected in one module per operation.
**Use when.** The set of node types is stable but operations grow; related behavior should stay together in one place; an operation must accumulate state across a traversal.
**Do not use when.** New node types appear often, since each one forces a change to every visitor; the node internals must be exposed to visitors, weakening encapsulation; the language has pattern matching that handles it more simply.
**Non-OOP equivalent.** Pattern matching over an algebraic data type: one function per operation with a case per variant (`area(shape)` matching `Circle | Rect`); this is the idiomatic form and trades the expression problem the other way. Multimethods and type-class dispatch also fit. Procedural code uses a switch on a tag field.
**Related.** Composite supplies the structure; Iterator walks it. Interpreter nodes are common targets. Command and Strategy encapsulate a single operation, Visitor a family over many types.
