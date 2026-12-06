<!-- Created by AI assistant using Copilot SDK in VS Code; model: gpt-6-luna. -->

## Question 1

`DragonRoost` is being created outside Spring. The embedded console's `HeraldServlet` reads the `runeprovider` init parameter, then instantiates that class with `Class.forName(className).newInstance()` ([HeraldServlet.java](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java)). That creates an ordinary Java object: `@Component` does not make it a Spring bean, so Spring never processes its `@Autowired` field and `dragonrider` stays `null`. The `<bean id="dragon-rider" ...>` definition only helps if it is loaded by a Spring context; it does not change how this servlet constructs the provider.

Configure a Spring web application context that loads both the `DragonRider` bean and `DragonRoost`, then have the servlet obtain the provider from that context (for example, replace the reflective `newInstance()` with a lookup through `WebApplicationContextUtils.getRequiredWebApplicationContext(getServletContext()).getBean(className)`). Alternatively, after constructing the provider, explicitly pass it through Spring's autowiring support. Ensure component scanning includes `DragonRoost` and that the `DragonRider` bean is in the same context. The servlet's current implementation does neither, so the provider's annotations alone cannot fix the null field.

## Question 2

The JDBC store does not include an application identifier in feature records; applications sharing the same store tables therefore share the state for a given feature UID. Give each application its own `DragonRider` instance and isolated persistence namespace. The simplest options are a separate database/schema per application, or separate table names in the shared database.

For table isolation, configure each application's `TreasuryLedger` with its own `JdbcQueryBuilder` prefix, for example:

```java
TreasuryLedger app1Store = new TreasuryLedger(dataSource);
app1Store.setQueryBuilder(new JdbcQueryBuilder("DEV_APP1_", ""));

TreasuryLedger app2Store = new TreasuryLedger(dataSource);
app2Store.setQueryBuilder(new JdbcQueryBuilder("DEV_APP2_", ""));
```

Then wire each store into that application's `DragonRider` bean. App1 and App2 can both use the UID `TestFeature`, but their state is stored in different tables. `JdbcQueryBuilder` constructs table names from the configured prefix and suffix ([JdbcQueryBuilder.java](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java)); the repository tests this pattern with `T_DRAGONRIDER_..._01` tables ([WillowLedgerRelicVaultPrefixTest.java](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store/WillowLedgerRelicVaultPrefixTest.java)). Use distinct namespaces per application and environment, and apply the same isolation to other persisted DragonRider stores if their data must also be application-specific.

## Question 3

For the embedded console, the page template links to `{SERVLET_CONTEXT}?rsc=css` ([dragon-rider-template.html](../../data/dragon-rider/dragon-rider-web/src/main/resources/dragon-rider-template.html)). `HeraldServlet` delegates that request to `ConsoleRenderer`, which serves the classpath resource `dragonrider-embedded.css`; its `.table` and cell rules are in [dragon-rider-embedded.css](../../data/dragon-rider/dragon-rider-web/src/main/resources/dragon-rider-embedded.css). To customize it, add an application-owned resource with that same name at the classpath root (for example, `src/main/resources/dragonrider-embedded.css`) if the application resource takes precedence over the dependency's copy, then verify the `?rsc=css` response. The renderer caches the CSS, so restart the app after changes. If resource shadowing is not supported in your runtime, build a customized DragonRider web module or fork the dependency; the embedded template does not provide a separate custom-CSS setting.

For the newer MVC console, `view-header.html` loads `static/css/style.css`; add a custom stylesheet after the bundled styles in the host-owned template, or customize that resource in a fork. For a table that is clipped horizontally, try a scrollable wrapper and cell wrapping, adjusting selectors to the affected table:

```css
.widget-content {
  overflow-x: auto;
}

.widget-content .table th,
.widget-content .table td {
  white-space: normal;
  overflow-wrap: anywhere;
}
```

Changing a CSS file inside the downloaded Maven JAR is only a local workaround and will be lost when the dependency is refreshed.

## Question 4

`autoCreate(true)` does **not** create the database schema. In DragonRider it only sets the flag for automatically creating feature records when a feature is missing ([DragonRider.java](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java)). Schema initialization is a separate operation: `DragonRider.createSchema()` calls `createSchema()` on its configured feature, property, and event stores. The shown bean does not call it, so invoke it after wiring the stores and before returning/using the bean:

```kotlin
dragonrider.createSchema()
dragonrider.autoCreate(true)
return dragonrider
```

The JDBC stores then create their tables using the configured `DataSource` ([TreasuryLedger.java](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/TreasuryLedger.java), [CustodyLedger.java](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/CustodyLedger.java), [AuditLedger.java](../../data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/AuditLedger.java)). Confirm that the JDBC URL selects the intended database and that its user can create tables. `driverClass` is injected but unused because this configuration directly instantiates `MysqlDataSource`.

If `createSchema()` itself still raises `BadSqlGrammarException`, inspect the exception's underlying MySQL message and the exact generated SQL to identify which statement failed; the repository uses generic JDBC DDL in `JdbcQueryBuilder`, so a database-specific incompatibility may require adjusted DDL or a migration script.
