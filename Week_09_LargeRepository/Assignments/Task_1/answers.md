# Question 1

`HeraldServlet` creates the configured provider itself: its `init` method loads the class with `Class.forName()` and calls `newInstance()`. That object is not the Spring-managed `@Component`, so Spring never processes its `@Autowired` field and `dragonrider` remains `null`.

Have the servlet obtain `DragonRoost` from the web application's Spring `WebApplicationContext` instead of constructing it directly. Alternatively, update the servlet to pass the constructed provider through Spring's `AutowireCapableBeanFactory.autowireBean()` before calling `getDragonRider()`. Ensure the application context scans `DragonRoost` and defines the `DragonRider` bean. The relevant instantiation is in [`HeraldServlet.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java).

## Question 2

The JDBC store identifies a feature by its UID: DRAGONRIDER reads the feature using that UID, and `TreasuryLedger` queries the shared database with `WHERE FEAT_UID = ?`. Therefore, applications using the same store and the same UID share one enabled/disabled value.

Give each application's feature a distinct, consistently used UID, such as `App1.TestFeature` and `App2.TestFeature`, and have each application check its own UID. If the applications must keep the same UID, isolate them with separate stores or database schemas instead. This follows the UID lookup in [`DragonRider.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java) and the SQL query in [`JdbcQueryBuilder.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java).

## Question 3

Do not edit the DRAGONRIDER JAR in Maven's local cache; Maven can replace it during a build. In the embedded console, the page loads its CSS from `?rsc=css`, and `ConsoleRenderer` serves the bundled `dragonrider-embedded.css`. Its template does not provide a hook for appending an application stylesheet. Although `DragonRiderServlet` defines a `customCSS` init parameter, the 1.8.3 source only stores that value in the servlet context and does not include it in the page template.

For a durable change, customize/fork the `dragon-rider-web` module so its template or resource handler includes an application-owned stylesheet after DRAGONRIDER's CSS, then publish and use that artifact. Target the table with a scoped CSS selector and adjust its width/overflow rules; if maintaining a fork is not practical, render the console through an application-owned page where you control the markup and styles. Relevant implementation: [`ConsoleRenderer.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/ConsoleRenderer.java), [`dragon-rider-template.html`](../../data/dragon-rider/dragon-rider-web/src/main/resources/dragon-rider-template.html), and [`DragonRiderServlet.java`](../../data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/DragonRiderServlet.java).

## Question 4

`autoCreate(true)` does not create database tables; it tells `DragonRider` to create a missing feature when that feature is requested. After configuring the JDBC stores, call `dragonrider.createSchema()` during application startup. It delegates schema creation to the configured feature, property, and event stores, so make sure the target database/schema already exists and the database user has permission to create tables.

If `BadSqlGrammarException` still occurs, inspect its nested MySQL exception and the exact SQL statement that failed. Confirm the JDBC URL targets the intended database/schema and use that error to check for a dialect/SQL compatibility issue or insufficient privileges; the exception name alone does not identify the cause. See [`DragonRider.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java) for `autoCreate` and `createSchema()`, and [`RelicLedger.java`](../../data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/RelicLedger.java) for JDBC schema creation.