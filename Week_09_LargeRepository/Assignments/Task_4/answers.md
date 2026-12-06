<!-- Created by AI assistant using Copilot SDK in VS Code; model: gpt-6-luna. -->

# Question 1

`HeraldServlet` loads the configured class with `Class.forName()` and constructs it using `newInstance()`. That bypasses Spring, so `@Component` does not make this instance managed and Spring never injects its `@Autowired DragonRider` field. Declaring a `DragonRider` bean alone will not change that.

For this servlet, let Spring process injection on the manually constructed provider in its no-argument constructor:

```java
import org.springframework.web.context.support.SpringBeanAutowiringSupport;

public DragonRoost() {
    SpringBeanAutowiringSupport.processInjectionBasedOnCurrentContext(this);
}
```

This requires the web application's root Spring context to be initialized and to contain the `DragonRider` bean. Alternatively, change `HeraldServlet` to retrieve the provider from the Spring `WebApplicationContext` rather than calling `newInstance()`. Note that `HeraldServlet` does not invoke a provider's static `getInstance()` method; the separate `DragonRiderServlet` does. See [`HeraldServlet.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java) and [`DragonRiderServlet.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/DragonRiderServlet.java).

## Question 2

The shared JDBC store keys feature state by feature UID, not by application or environment. Its `DRAGONRIDER_FEATURES` table uses `FEAT_UID` as the primary key, and lookups and enable/disable updates match rows by that UID. Therefore, if both applications use the UID `TestFeature` in DEV, they read and change the same stored state.

Give each application's feature a distinct UID and use that UID consistently in its definition and checks—for example, `App1.TestFeature` for App1 and `App2.TestFeature` for App2. Both applications can continue using the same store, while their separate feature rows can have different enabled values. A feature group does not provide application-specific state. If the literal UID must remain `TestFeature` in both applications, isolate their stores (for example, with separate databases/schemas) or customize the store to include an application key in every lookup and update. See [`JdbcQueryBuilder.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java) for the UID primary key and UID-based queries.

## Question 3

For the embedded console, the page requests its stylesheet from `?rsc=css`. `ConsoleRenderer` serves the classpath resource `dragonrider-embedded.css` and caches its contents on first use; it does not expose a parameter for appending application CSS. The `customCSS` init parameter belongs to the separate `DragonRiderServlet` path and is not used by the embedded `HeraldServlet`.

For a quick override, package a resource named `dragonrider-embedded.css` in the application, based on the dependency's stylesheet, and add your table rules at the end. Verify that the application resource wins classpath lookup by checking the response from `/dragon-rider-console?rsc=css`; restart the application after changes because the CSS is cached. For a reliable, maintainable change when resource precedence is unsuitable, fork or customize the `dragon-rider-web` module, update its stylesheet (or template to link an application-owned stylesheet), and use the rebuilt artifact. Avoid editing the JAR in Maven's local cache, since builds can replace it. See [`ConsoleRenderer.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/ConsoleRenderer.java), [`dragon-rider-template.html`](../../data/dragon-rider/dragon-rider-web/src/main/resources/dragon-rider-template.html), and [`DragonRiderServlet.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/DragonRiderServlet.java).

## Question 4

`autoCreate(true)` enables creation of missing feature records when they are requested; it does not create the database schema. After configuring the feature, property, and event stores, explicitly create their tables during startup:

```kotlin
dragonrider.audit(true)
dragonrider.autoCreate(true)
dragonrider.createSchema()
return dragonrider
```

`createSchema()` delegates to each configured store. Confirm the database named by the JDBC URL already exists and that the configured user can create tables. If `BadSqlGrammarException` remains, inspect its nested `SQLException` and the exact SQL that failed; that exception alone does not identify whether the issue is the database/schema, SQL compatibility, or permissions. See [`DragonRider.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java) and the JDBC schema implementations [`TreasuryLedger.java`](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/TreasuryLedger.java), [`CustodyLedger.java`](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/CustodyLedger.java), and [`AuditLedger.java`](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/AuditLedger.java).
