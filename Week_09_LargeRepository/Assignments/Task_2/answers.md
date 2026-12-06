<!-- Created by AI assistant using Copilot SDK in VS Code; model: gpt-6-luna. -->

# Question 1

The problem is that `HeraldServlet` does not ask Spring for `DragonRoost`: it calls `Class.forName(...).newInstance()` itself. Spring can create the `DragonRider` bean, but it will not inject that bean into this separately constructed provider, so its `@Autowired` field stays `null`.

With the servlet as written, make the manually created provider request Spring injection in its no-argument constructor:

```java
public DragonRoost() {
    SpringBeanAutowiringSupport.processInjectionBasedOnCurrentContext(this);
}
```

This requires the Spring web application context to be initialized before the servlet and to contain the `DragonRider` bean. The cleaner alternative is to change or extend `HeraldServlet` so it retrieves `DragonRoost` from the web application's `WebApplicationContext` instead of calling `newInstance()`. Merely declaring the `DragonRider` bean or annotating the provider with `@Component` does not make an object created with `newInstance()` Spring-managed. This behavior is visible in [`HeraldServlet.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java).

## Question 2

`TreasuryLedger` has one shared row per feature UID: `FEAT_UID` is the primary key, and feature lookups and enable/disable operations use that UID. Therefore, if App1 and App2 both use `TestFeature`, they are changing and reading the same state. A feature group does not provide per-application isolation.

Use distinct UIDs in each application's feature definition and checks, for example:

```xml
<!-- App1 -->
<feature uid="App1.TestFeature" enable="true" />

<!-- App2 -->
<feature uid="App2.TestFeature" enable="false" />
```

Then App1 must check `App1.TestFeature` and App2 must check `App2.TestFeature` (for example, with `dragonRider.check("App1.TestFeature")`). If both applications must keep the literal UID `TestFeature`, the shared store cannot hold separate states for them; use separate stores/database schemas or implement an application-scoped store that namespaces the UID on every read and write. See the `FEAT_UID` primary key in [`JdbcQueryBuilder.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java) and the UID-based `check`/lookup in [`DragonRider.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java).

## Question 3

For the embedded console, the stylesheet is not something to edit inside IntelliJ's Maven cache. The HTML requests `?rsc=css`, and `ConsoleRenderer` loads the classpath resource named `dragonrider-embedded.css`. Put an application-owned resource with that same name at `src/main/resources/dragonrider-embedded.css`; copy the dependency's stylesheet into it and append your table-specific rules at the end. The renderer uses `ClassLoader.getResourceAsStream`, so verify that the deployed application's resource wins classpath lookup (and that the CSS response at `?rsc=css` contains your rules). Restart the app after changing it because the renderer caches the CSS in memory.

The `customCSS` init parameter in this version is stored by `DragonRiderServlet`, but the supplied page template does not link to it. If the classloader cannot resolve your app's resource ahead of the dependency's copy, customize/fork the web module and its resource/template handling instead. See [`ConsoleRenderer.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/ConsoleRenderer.java), [`ConsoleConstants.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/ConsoleConstants.java), and [`dragon-rider-template.html`](../../data/dragon-rider/dragon-rider-web/src/main/resources/dragon-rider-template.html).

## Question 4

The shown bean config never initializes the schema. `autoCreate(true)` only tells DRAGONRIDER to create a missing feature record when it is requested; it does not create database tables. After wiring the three stores, explicitly create their schemas before returning the bean:

```kotlin
dragonrider.audit(true)
dragonrider.autoCreate(true)
dragonrider.createSchema()
return dragonrider
```

`createSchema()` delegates to the feature, property, and event stores, so the database named in the JDBC URL must already exist and the user must have permission to create tables. If this call still throws `BadSqlGrammarException`, inspect the nested MySQL `SQLException` and the exact DDL that failed; that exception alone does not identify whether the issue is the selected database, SQL compatibility, or permissions. In the shown config, `driverClass` is injected but never used; the `MysqlDataSource` is configured directly. See [`DragonRider.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java) and the JDBC store implementations [`TreasuryLedger.java`](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/TreasuryLedger.java), [`CustodyLedger.java`](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/CustodyLedger.java), and [`AuditLedger.java`](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/AuditLedger.java).
