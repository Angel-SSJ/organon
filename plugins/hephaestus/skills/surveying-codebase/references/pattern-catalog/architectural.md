# Architectural patterns

Architectural patterns shape a whole application or a major slice of it: how code is divided into layers or modules, which direction dependencies may point, and how data and control move between them. They are not tied to object orientation; each one applies equally to modules, functions and services. Detection signals here rely on folder layout, import direction between modules, and the shape of data flow, and a folder name alone is never enough: confirm that the dependency arrows match the claimed structure. Choose one only when a requirement creates the need, and prefer the pattern already used by the codebase.

## Layered

**Intent.** Organize code into horizontal tiers (for example presentation, application, domain, data access) where each tier may depend only on the tier directly below it.
**Problem.** Without a rule about who may call whom, user interface code, business rules and storage details mix together, and any change ripples everywhere.
**Detection signals.** Top-level folders or packages that read as a stack, with imports pointing in one direction only: upper tiers import lower ones, never the reverse. Database or HTTP client calls found only in the lowest tier. Request handlers that call a middle tier which calls a persistence tier. A dependency graph that is acyclic and forms a vertical chain. Violations appear as lower-tier files importing from upper ones, or controllers issuing queries directly.
**Use when.** The application is a conventional request-driven system; the team wants a simple, widely understood structure; responsibilities are clearly separable by technical concern.
**Do not use when.** Business rules must be independent of the database (the domain then depends on persistence, so consider Hexagonal or Clean); layers end up as pass-through functions that only forward calls; features cut across all tiers so each change touches every folder, in which case slicing by feature is better.
**Non-OOP equivalent.** The same stack of modules or directories in any paradigm: handlers call service functions, which call repository functions or SQL files. A functional core with an imperative shell is a two-layer version. Procedural code expresses it as translation units with one-way includes.
**Related.** Hexagonal and Clean invert the dependency toward the domain, which Layered does not. Service Layer and Repository are typical occupants of the middle and bottom tiers. Modular monolith slices vertically where Layered slices horizontally.

## Hexagonal (Ports and Adapters)

**Intent.** Keep the application core free of delivery and infrastructure details by letting it talk to the outside only through interfaces it defines (ports), implemented by replaceable adapters.
**Problem.** Business logic gets entangled with frameworks, databases and external services, so it is hard to test without them and hard to swap them.
**Detection signals.** The core module (domain plus use cases) imports nothing from web, database or vendor packages. Interfaces for outbound needs are declared inside the core, and their implementations live in separate adapter modules that import the core, so dependency arrows point inward. Inbound drivers (HTTP handlers, CLI, message consumers) call core entry points rather than the reverse. Tests wire the core with in-memory fakes in place of adapters. A composition root is the single place where concrete adapters are chosen.
**Use when.** The domain is rich and long-lived; the same logic is driven from several channels (API, queue, batch); infrastructure choices are likely to change; fast tests without I/O matter.
**Do not use when.** The application is a thin CRUD wrapper with no real logic, where the extra ports and mappings are overhead; the team cannot keep the inward rule from eroding; an interface exists for every call though nothing is ever swapped.
**Non-OOP equivalent.** A pure functional core that takes data and returns decisions, with an imperative shell that performs I/O; ports are function types or records of functions passed in (`deps = {save_order, send_email}`); effect systems or reader-style environments provide them. Elixir behaviours and Go consumer-side interfaces play the same role.
**Related.** Clean and Onion are close variants with named concentric rings. Layered points the dependencies downward toward storage, Hexagonal points them toward the core. Adapter is the structural pattern used for the outer ring. Repository is a typical port.

## Clean/Onion

**Intent.** Arrange code in concentric rings (entities, use cases, interface adapters, frameworks) where source dependencies point only inward, so policy never depends on mechanism.
**Problem.** Frameworks and storage change faster than business rules, yet are often what the rules import, making upgrades risky and tests slow.
**Detection signals.** Ring-like folder layout in which the innermost rings contain no framework imports, and outer rings import inner ones and never the reverse. Use-case classes or functions that accept and return plain data structures, not framework request or ORM objects. Interfaces for gateways defined in the use-case ring and implemented outside. Data mapping at ring boundaries. A dependency checker or lint rule that forbids inner-to-outer imports.
**Use when.** The business rules are complex and must outlive framework choices; many delivery mechanisms or data stores are expected; strict boundaries are enforceable in review or by tooling.
**Do not use when.** The domain is simple, so ring boundaries mean mapping the same fields between near-identical structures; the team is small and delivery speed dominates; the project is a short-lived prototype.
**Non-OOP equivalent.** Pure functions for entities and policies in the inner modules; outer modules supply I/O functions injected inward; data is passed as plain records or maps. In functional languages this is the "functional core, imperative shell" arrangement with explicit effect boundaries.
**Related.** Hexagonal is the same dependency rule expressed as ports and sides, not rings. Layered is its non-inverted ancestor. Service Layer corresponds to the use-case ring. Repository is the usual gateway.

## MVC/MVVM

**Intent.** Separate the information a screen shows (model), how it is presented (view), and the logic that mediates user input (controller, or view-model that exposes bindable state).
**Problem.** Interface code that mixes data handling, display and input handling is hard to test and to change, and the same data often needs several views.
**Detection signals.** Three clearly distinct groups of files: views or templates that contain display markup and little logic; models holding data and rules; controllers or view-models that receive input and prepare data. Views import the model or view-model but not the reverse; the model has no reference to any view. In MVVM, declarative bindings link view elements to observable fields on the view-model, and the view-model has no reference to the view. Routes map to controller entry points.
**Use when.** An interactive interface or server-rendered web application has several views over the same data; UI logic needs unit tests without rendering; designers and developers work separately.
**Do not use when.** The interface is trivial; business rules are being placed inside controllers or views (fat controller, smart view) rather than the model or a service; the framework already imposes a different component model that conflicts with a forced MVC structure.
**Non-OOP equivalent.** A unidirectional loop: state value, a pure `view(state)` function that returns a description of the screen, and an `update(state, message)` function (Elm-style, or reducer-based UIs). Server-side, handlers (controllers) call functions producing data, then pass it to template functions. Immediate-mode UIs follow a procedural version.
**Related.** Observer is the mechanism behind bindings and model-to-view notifications. Mediator resembles the controller role. Service Layer sits beneath controllers. Presenter-style variants differ in how passive the view is.

## Microkernel/Plugin

**Intent.** Keep a small stable core that provides essential services and a registration mechanism, with features supplied as independent plugins that attach to it.
**Problem.** A product must be extended or customized by third parties or by separate teams without modifying or redeploying the core, and optional features should not burden everyone.
**Detection signals.** A core module that defines extension interfaces and a registry, discovers plugins (through a directory scan, manifest, or dependency-injection container), and calls them through those interfaces. Plugin modules depend on the core's interface package but the core never imports any plugin. Plugins share no direct imports of each other. Feature toggling by adding or removing a folder or package. Versioned extension contracts.
**Use when.** Behavior varies by customer or deployment; third-party extension is a goal; features have independent lifecycles; the core can remain small and stable.
**Do not use when.** There are no real extenders, only one "plugin" ever written; the extension interfaces are unstable so every core change breaks plugins; plugins need deep access to core internals, which defeats the boundary.
**Non-OOP equivalent.** A registry map of names to functions (`hooks["on_save"].append(fn)`), a dynamic library loaded at startup with a known entry symbol (`init(api)`), or a configuration-driven pipeline of steps loaded by name. Editors, build tools and compilers commonly expose hook tables.
**Related.** Strategy and Factory Method are the in-process mechanisms; Template Method supplies hook points. Pipes and Filters can be built as plugins. Hexagonal adapters are plugins for an application's ports. Modular monolith modules are more tightly integrated than plugins.

## Pipes and Filters

**Intent.** Break a processing task into independent steps (filters), each consuming an input stream and producing an output stream, linked by connectors (pipes).
**Problem.** A transformation is long and made of reusable stages; a monolithic routine is hard to test, reorder or run concurrently.
**Detection signals.** A series of components with a uniform input/output shape, wired in sequence by a configuration, a composition expression or a queue between them, with no filter calling another filter directly. Each stage is stateless or keeps only local state. Data flows forward one way. Stages can be reordered or inserted without editing neighbors. Typical sites: ETL jobs, compilers, image processing, log processing, shell scripts joined with a vertical bar.
**Use when.** Work decomposes into sequential transformations; stages should be reusable and testable alone; streaming or parallelism is desirable.
**Do not use when.** Stages need rich shared state or two-way interaction; the process is interactive and needs low latency per request; errors and partial failure handling become harder than in one function; conversion between stage formats costs more than it saves.
**Non-OOP equivalent.** Function composition (`read >> parse >> validate >> enrich >> write`), stream or iterator pipelines, unix pipes, dataflow frameworks, and generator chains. This is a native functional style.
**Related.** Chain of Responsibility passes a request until one handler stops it, whereas filters each always transform. Decorator layers wrap around one call. Event-driven systems link stages through a broker. Iterator and Observer are the in-process mechanics.

## Event-driven/Publish–Subscribe

**Intent.** Let components communicate by emitting and reacting to events through a broker or bus, so producers and consumers do not know each other.
**Problem.** Direct calls couple producers to every consumer and make workflows synchronous; adding a reaction means editing the sender, and failures of slow consumers block the producer.
**Detection signals.** A message broker, queue, topic or in-process bus as an intermediary; producers publish records and do not import consumers; consumers subscribe by topic or type and are deployed or registered separately. Handlers that take an event and act with no return value expected. Event type definitions shared as a contract module. Outbox tables, retry and dead-letter configuration, idempotency keys, and eventual-consistency workarounds in the code.
**Use when.** Several independent parts react to the same occurrence; work can happen asynchronously; load smoothing or loose coupling between teams or services matters; reactions will be added over time.
**Do not use when.** The caller needs an immediate answer or a transactional guarantee across steps; the flow is hard to trace and nobody can tell what reacts to what; ordering, duplicates and failures are not handled; a plain call between two parts would be sufficient.
**Non-OOP equivalent.** A map from event type to a list of handler functions; message queues and streams with consumer functions; reactive streams; actor mailboxes; callbacks in event loops. Serverless functions triggered by topics are the deployed form.
**Related.** Observer is the in-process, direct version without a broker. Mediator centralizes rules. Event Sourcing stores events as the system of record. Saga coordinates multi-step workflows over events. CQRS often feeds its read side from events.

## CQRS

**Intent.** Separate operations that change state (commands) from operations that read it (queries), allowing each side its own model, optimization and possibly storage.
**Problem.** A single model must serve complex write rules and varied, performance-sensitive read views, so it is compromised on both sides.
**Detection signals.** Distinct code paths for writes and reads: command handlers that load aggregates, enforce invariants and persist, and query handlers that return flat view shapes (often straight SQL or a denormalized table) without passing through domain objects. Separate model or DTO types for each side. Read models updated by projections from events or from a sync step. Possibly separate stores or replicas. Read-side code never calls write-side logic.
**Use when.** Read and write workloads differ greatly in shape or scale; read views need denormalized data; write-side invariants are complex; the team accepts eventual consistency between sides where separate stores are used.
**Do not use when.** The application is simple CRUD where one model fits both; the team lacks the capacity to maintain two models and the synchronization between them; strict read-your-writes consistency is needed everywhere. Applying it in the large when only a few screens need it is a frequent mistake.
**Non-OOP equivalent.** Write-side functions that take a command and current state and return events or new state; read-side functions that are plain queries or materialized views. In databases, views and materialized views are a lightweight form. Functional style naturally separates `decide(state, command) -> events` from `project(events) -> view`.
**Related.** Event Sourcing is frequently paired with it but is independent: CQRS needs no event log. Event-driven messaging carries the updates to the read side. Repository usually serves the write side only. Command pattern gives the write-side vocabulary.

## Event Sourcing

**Intent.** Store the sequence of facts that happened (events) as the source of truth, and derive current state by replaying them.
**Problem.** Storing only the latest state loses history, makes auditing and debugging hard, and cannot answer how a state came to be or what it was at a past time.
**Detection signals.** An append-only event table or stream per entity or aggregate, with no updates or deletes of past rows. State is rebuilt by folding events through an apply function, optionally accelerated by snapshots. Events carry a version or sequence used for optimistic concurrency. Projections consume the stream to build read tables. Event schemas have upcasting or versioning logic.
**Use when.** Auditability and a full history are requirements; temporal queries or replay are needed; the domain is naturally expressed as facts; multiple read models derive from one log.
**Do not use when.** The domain has no need for history; the team is not ready for event schema evolution, replay cost and eventual consistency; personal data must be erased and an immutable log conflicts with that; simple tables with an audit column would do.
**Non-OOP equivalent.** A left fold: `state = events.reduce(apply, initial)`. A write-ahead log or ledger in procedural and database code, version control histories, and accounting journals are the same idea. Functional languages model it as `decide` and `evolve` functions.
**Related.** CQRS often builds its read side from the event log. Memento snapshots state, Event Sourcing keeps every change. Command is the request, the event is the recorded outcome. Event-driven architecture transports events, Event Sourcing persists them.

## Repository

**Intent.** Give the domain a collection-like interface for retrieving and storing aggregates, hiding the persistence mechanism behind it.
**Problem.** Business logic that issues queries and mapping code directly is coupled to the storage technology and cluttered with data access detail.
**Detection signals.** An interface, defined near the domain or use cases, with operations such as find by identity, find by criterion, and save or remove, returning domain-shaped values, not rows or ORM records. One implementation per storage technology, in a separate data module that imports the domain. Callers in the domain and application tiers hold only the interface. An in-memory implementation used in tests. Query text and mapping code contained in a single module per aggregate.
**Use when.** The domain model is richer than a table; business code should be testable without a database; storage may change; queries per aggregate are well defined.
**Do not use when.** The application is simple enough that the ORM or query builder already gives a clean API (a repository over an ORM that only forwards calls adds a layer for nothing); reporting queries need flexible joins that a per-aggregate interface cannot express; the interface grows into a generic pass-through exposing every query possibility.
**Non-OOP equivalent.** A module of functions (`find_order(id)`, `save_order(order)`) or a record of such functions passed as a dependency; in functional style, a port type with those two signatures and an interpreter per back end. Data-access modules in procedural code play the same role.
**Related.** Unit of Work coordinates a set of repositories in one transaction. Service Layer is its main caller. Hexagonal treats it as an outbound port. Adapter implements it over a specific store. Data mapper and active record are persistence styles beneath it.

## Unit of Work

**Intent.** Track the changes made to loaded entities during one business operation and commit them together atomically, as a single transaction.
**Problem.** Several repositories or updates take part in one logical operation, and without coordination partial writes, redundant saves or inconsistent transaction boundaries appear.
**Detection signals.** A scoped object or context that records new, changed and removed entities (or opens a transaction) and has one commit and one rollback point, shared by the repositories used within an operation. Application-level handlers that begin a scope, do work through several repositories, and finish with a single commit. ORM sessions with change tracking and a flush step. Transaction management code that is absent from the domain and concentrated at the boundary.
**Use when.** One operation spans multiple aggregates or tables and must succeed or fail as a unit; you want a single place to manage transactions; change tracking reduces redundant writes.
**Do not use when.** Operations touch a single record, so the database's own transaction suffices; the work spans several services or stores where a local transaction cannot provide atomicity (use a Saga); long-lived scopes hold locks or stale state.
**Non-OOP equivalent.** A function that wraps work in a transaction (`with_transaction(db, fn)`) and commits or rolls back at the end; an explicit list of pending writes flushed in one batch; database transactions in procedural code; an `Ecto.Multi` or similar composable transaction description in functional systems.
**Related.** Repository supplies the data operations that a unit of work coordinates. Service Layer defines the scope. Saga replaces it when a single transaction cannot span the operation. Memento resembles its rollback semantics only loosely.

## Service Layer

**Intent.** Define the application's operations as a set of use-case entry points that coordinate domain logic, persistence and side effects, behind a boundary that all delivery channels share.
**Problem.** With each controller, job or consumer assembling its own workflow, business orchestration is duplicated and drifts, and transaction and authorization concerns are scattered.
**Detection signals.** A module of operations expressed in business terms (place order, cancel subscription) that is the only thing called by controllers, jobs and command-line tools. Each operation loads data via repositories, invokes domain logic, manages the transaction and triggers notifications. The layer does not know about HTTP or the user interface and returns plain results. Controllers are thin and mostly translate inputs and outputs.
**Use when.** Several entry points (API, queue consumers, scheduled tasks) trigger the same operations; orchestration and transaction boundaries need a single home; controllers should stay thin.
**Do not use when.** The operations are single trivial reads or writes, so the layer only forwards calls; it absorbs domain rules itself and the domain becomes an anemic bag of data; it grows into a few huge classes that know everything.
**Non-OOP equivalent.** A module of use-case functions taking dependencies and plain inputs (`place_order(deps, cmd)`); in functional code, small composed workflows returning results or effects; handler functions per command in a command-bus design. In procedural code, an application module that sits between request parsing and data access.
**Related.** Facade is the structural pattern behind it. Clean/Onion places it in the use-case ring. Repository and Unit of Work are the collaborators it uses. Command objects often serve as its inputs. Saga is a service layer operation spanning services.

## Saga

**Intent.** Accomplish a business transaction that spans several services or stores as a sequence of local transactions, each paired with a compensating action to undo it if a later step fails.
**Problem.** A single atomic transaction cannot cover multiple independent services or databases, yet partial completion must not leave the system inconsistent.
**Detection signals.** A workflow with ordered steps across service boundaries, in which every forward step has a corresponding compensation (cancel, refund, release). A coordinator (orchestrator with explicit state per workflow instance) or a set of services that react to each other's events (choreography). Persisted saga state, timeouts, retries and idempotent handlers. Status fields such as pending, confirmed and compensated on records. No distributed transaction coordinator in use.
**Use when.** A business process crosses service or database boundaries; eventual consistency is acceptable; each step has a meaningful undo; failures mid-flow must be handled predictably.
**Do not use when.** A single database transaction can cover the work; steps cannot be compensated (they have irreversible effects, so order them last); the number of services is small and the added state tracking outweighs the benefit; strict isolation between concurrent workflows is required, since sagas lack it.
**Non-OOP equivalent.** A workflow engine or state machine described as data (`steps = [(do, undo), ...]`) run by a loop that executes steps and on failure runs the undos in reverse. Durable-execution libraries and process managers express it as ordinary functions. In Erlang or Elixir, a supervised process holds the saga state.
**Related.** Unit of Work gives atomicity within one store, Saga across stores. State models the workflow's progress. Event-driven architecture carries the choreography. Command and Event Sourcing supply messages and history. Process manager is another name for the orchestrated variant.

## Modular monolith

**Intent.** Deploy as one unit while organizing the code into well-bounded, loosely coupled modules, each owning its data and exposing a narrow public interface.
**Problem.** A large single codebase decays into a tangle where anything can call anything, yet splitting into services early brings operational and consistency costs the team does not need.
**Detection signals.** Top-level folders per business capability (not per technical layer), each with a small public entry point and private internals; cross-module imports pass only through that entry point. Each module owns its tables or schema, and no module joins into another's tables. Inter-module communication goes through explicit interfaces or in-process events. Boundary rules enforced by lint, architecture tests or build configuration. A single deployable artifact and one repository.
**Use when.** The domain splits into distinct capabilities; one team or a few teams share a codebase; you want the option to extract services later; operational simplicity matters.
**Do not use when.** Boundaries are not enforced, so the result is just a monolith with folders; the modules need independent scaling or deployment schedules; the domain is so small that modules add ceremony; shared database access across modules is unavoidable and unmanaged.
**Non-OOP equivalent.** Packages, namespaces or crates with explicit exports (module visibility, `internal` directories, `__init__` exports); each module as a library with a small API; in functional languages, modules with signatures that hide internals. Data ownership is expressed through schemas per module.
**Related.** Layered slices horizontally, this slices vertically, and each module may itself be layered or hexagonal. Microkernel modules are optional plugins, while these are all mandatory. Event-driven in-process messaging decouples modules. Moving to services is the same boundaries made physical; Saga then replaces local transactions.
