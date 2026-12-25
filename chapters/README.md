# Listings by chapter

Every code listing in the book, exactly as printed: 110 files. Each file is named by its section number, or by its lab and step.

- **Fragment** means the listing continues earlier code or needs a value filled in; the note says what. The assembled, runnable versions are in [`../harborline/`](../harborline/).
- Corrections are never made here. They are listed in [`../ERRATA.md`](../ERRATA.md).
- Not included: tree diagram of tenant, capacities, workspaces and items (not code); OneLake address pattern with placeholders (not code); example OneLake address (not code).

## Chapter 1. Why Microsoft Fabric

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`lab-01-step-6.py`](01-why-microsoft-fabric/lab-01-step-6.py) | Lab 1: Your first Fabric workspace and table | Python (Fabric notebook) |  |
| [`lab-01-step-8.sql`](01-why-microsoft-fabric/lab-01-step-8.sql) | Lab 1: Your first Fabric workspace and table | T-SQL, SQL analytics endpoint |  |

## Chapter 2. Tenants, capacities and workspaces

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`lab-02-step-1.sh`](02-tenants-capacities-and-workspaces/lab-02-step-1.sh) | Lab 2: Harborline's workspace layout and capacity monitoring | Shell (curl / Fabric CLI) |  |

## Chapter 3. OneLake: one data lake for the organization

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`3.1-how-onelake-is-organized.py`](03-onelake-one-data-lake-for-the-organization/3.1-how-onelake-is-organized.py) | 3.1 How OneLake is organized | Python (Fabric notebook) |  |
| [`lab-03-step-1.py`](03-onelake-one-data-lake-for-the-organization/lab-03-step-1.py) | Lab 3: Landing files and sharing tables with shortcuts | Python (Fabric notebook) |  |
| [`lab-03-step-5.py`](03-onelake-one-data-lake-for-the-organization/lab-03-step-5.py) | Lab 3: Landing files and sharing tables with shortcuts | Python (Fabric notebook) |  |
| [`lab-03-step-6.py`](03-onelake-one-data-lake-for-the-organization/lab-03-step-6.py) | Lab 3: Landing files and sharing tables with shortcuts | Python (Fabric notebook) |  |

## Chapter 4. The lakehouse

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`4.1-inside-a-lakehouse.sql`](04-the-lakehouse/4.1-inside-a-lakehouse.sql) | 4.1 Inside a lakehouse | T-SQL, SQL analytics endpoint |  |
| [`4.3-loading-and-upserting-tables-1.py`](04-the-lakehouse/4.3-loading-and-upserting-tables-1.py) | 4.3 Loading and upserting tables | Python (Fabric notebook) | Fragment: needs a stores_df DataFrame |
| [`4.3-loading-and-upserting-tables-2.py`](04-the-lakehouse/4.3-loading-and-upserting-tables-2.py) | 4.3 Loading and upserting tables | Python (Fabric notebook) | Fragment: needs a new_events_df DataFrame |
| [`4.3-loading-and-upserting-tables-3.py`](04-the-lakehouse/4.3-loading-and-upserting-tables-3.py) | 4.3 Loading and upserting tables | Python (Fabric notebook) |  |
| [`4.3-loading-and-upserting-tables-4.sql`](04-the-lakehouse/4.3-loading-and-upserting-tables-4.sql) | 4.3 Loading and upserting tables | Spark SQL, lakehouse notebook | Fragment: needs a staged_pos view |
| [`4.4-delta-features-you-will-use-daily-1.sql`](04-the-lakehouse/4.4-delta-features-you-will-use-daily-1.sql) | 4.4 Delta features you will use daily | Spark SQL, lakehouse notebook |  |
| [`4.4-delta-features-you-will-use-daily-2.py`](04-the-lakehouse/4.4-delta-features-you-will-use-daily-2.py) | 4.4 Delta features you will use daily | Python (Fabric notebook) | Fragment: needs the incoming DataFrame from 4.3 |
| [`4.4-delta-features-you-will-use-daily-3.sql`](04-the-lakehouse/4.4-delta-features-you-will-use-daily-3.sql) | 4.4 Delta features you will use daily | Spark SQL, lakehouse notebook |  |
| [`4.5-table-maintenance-1.sql`](04-the-lakehouse/4.5-table-maintenance-1.sql) | 4.5 Table maintenance | Spark SQL, lakehouse notebook |  |
| [`4.5-table-maintenance-2.sql`](04-the-lakehouse/4.5-table-maintenance-2.sql) | 4.5 Table maintenance | Spark SQL, lakehouse notebook |  |
| [`lab-04-step-2.py`](04-the-lakehouse/lab-04-step-2.py) | Lab 4: Harborline's first silver and gold tables | Python (Fabric notebook) |  |
| [`lab-04-step-4.sql`](04-the-lakehouse/lab-04-step-4.sql) | Lab 4: Harborline's first silver and gold tables | Spark SQL, lakehouse notebook |  |
| [`lab-04-step-5.py`](04-the-lakehouse/lab-04-step-5.py) | Lab 4: Harborline's first silver and gold tables | Python (Fabric notebook) |  |
| [`lab-04-step-6.sql`](04-the-lakehouse/lab-04-step-6.sql) | Lab 4: Harborline's first silver and gold tables | T-SQL, SQL analytics endpoint |  |

## Chapter 5. Data Factory: pipelines and Copy Jobs

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`5.3-pipelines-activities-parameters-and-control-flow.txt`](05-data-factory-pipelines-and-copy-jobs/5.3-pipelines-activities-parameters-and-control-flow.txt) | 5.3 Pipelines: activities, parameters and control flow | Pipeline expressions |  |
| [`lab-05-step-1-1.py`](05-data-factory-pipelines-and-copy-jobs/lab-05-step-1-1.py) | Lab 5: Harborline's nightly load pipeline | Python (Fabric notebook) |  |
| [`lab-05-step-1-2.py`](05-data-factory-pipelines-and-copy-jobs/lab-05-step-1-2.py) | Lab 5: Harborline's nightly load pipeline | Python (Fabric notebook) | Fragment: replaces the incoming definition in Lab 4 step 2 |
| [`lab-05-step-7.txt`](05-data-factory-pipelines-and-copy-jobs/lab-05-step-7.txt) | Lab 5: Harborline's nightly load pipeline | Alert message with pipeline expressions |  |

## Chapter 6. Dataflow Gen2 and Power Query at scale

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`6.1-how-dataflow-gen2-works.pq`](06-dataflow-gen2-and-power-query-at-scale/6.1-how-dataflow-gen2-works.pq) | 6.1 How Dataflow Gen2 works | Power Query M |  |
| [`lab-06-step-1.py`](06-dataflow-gen2-and-power-query-at-scale/lab-06-step-1.py) | Lab 6: Loading the supplier price list with Dataflow Gen2 | Python (Fabric notebook) |  |

## Chapter 7. Mirroring and zero-copy integration

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`7.3-open-mirroring-for-any-source.json`](07-mirroring-and-zero-copy-integration/7.3-open-mirroring-for-any-source.json) | 7.3 Open mirroring for any source | JSON |  |
| [`7.4-using-mirrored-data.py`](07-mirroring-and-zero-copy-integration/7.4-using-mirrored-data.py) | 7.4 Using mirrored data | Python (Fabric notebook) | Fragment: needs last_processed_version and mirrored_orders_path |
| [`lab-07-step-3.py`](07-mirroring-and-zero-copy-integration/lab-07-step-3.py) | Lab 7: Mirroring loyalty orders with open mirroring | Python (Fabric notebook) |  |
| [`lab-07-step-5.py`](07-mirroring-and-zero-copy-integration/lab-07-step-5.py) | Lab 7: Mirroring loyalty orders with open mirroring | Python (Fabric notebook) | Fragment: continues Lab 7 step 3 |
| [`lab-07-step-6.sql`](07-mirroring-and-zero-copy-integration/lab-07-step-6.sql) | Lab 7: Mirroring loyalty orders with open mirroring | T-SQL, SQL analytics endpoint |  |

## Chapter 8. Spark data engineering

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`8.3-notebooks-spark-job-definitions-and-orchestration.py`](08-spark-data-engineering/8.3-notebooks-spark-job-definitions-and-orchestration.py) | 8.3 Notebooks, Spark job definitions and orchestration | Python (Fabric notebook) |  |
| [`8.4-performance-the-native-execution-engine-file-layout-and-1.conf`](08-spark-data-engineering/8.4-performance-the-native-execution-engine-file-layout-and-1.conf) | 8.4 Performance: the native execution engine, file layout and tuning | Spark property |  |
| [`8.4-performance-the-native-execution-engine-file-layout-and-2.sql`](08-spark-data-engineering/8.4-performance-the-native-execution-engine-file-layout-and-2.sql) | 8.4 Performance: the native execution engine, file layout and tuning | Spark SQL, lakehouse notebook |  |
| [`8.5-materialized-lake-views.sql`](08-spark-data-engineering/8.5-materialized-lake-views.sql) | 8.5 Materialized lake views | Spark SQL, lakehouse notebook |  |
| [`lab-08-step-4-1.sql`](08-spark-data-engineering/lab-08-step-4-1.sql) | Lab 8: A faster environment and a gold layer of materialized lake views | Spark SQL, lakehouse notebook |  |
| [`lab-08-step-4-2.sql`](08-spark-data-engineering/lab-08-step-4-2.sql) | Lab 8: A faster environment and a gold layer of materialized lake views | Spark SQL, lakehouse notebook |  |
| [`lab-08-step-4-3.sql`](08-spark-data-engineering/lab-08-step-4-3.sql) | Lab 8: A faster environment and a gold layer of materialized lake views | Spark SQL, lakehouse notebook |  |

## Chapter 9. Python, notebooks and developer workflow

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`9.1-python-notebooks-without-spark.py`](09-python-notebooks-and-developer-workflow/9.1-python-notebooks-without-spark.py) | 9.1 Python notebooks without Spark | Python (Fabric notebook) |  |
| [`9.2-semantic-link-python-on-top-of-semantic-models.py`](09-python-notebooks-and-developer-workflow/9.2-semantic-link-python-on-top-of-semantic-models.py) | 9.2 Semantic link: Python on top of semantic models | Python (Fabric notebook) |  |
| [`9.3-user-data-functions.py`](09-python-notebooks-and-developer-workflow/9.3-user-data-functions.py) | 9.3 User Data Functions | Python (Fabric notebook) |  |
| [`9.4-the-developer-loop.sh`](09-python-notebooks-and-developer-workflow/9.4-the-developer-loop.sh) | 9.4 The developer loop | Shell (curl / Fabric CLI) |  |
| [`lab-09-step-2.py`](09-python-notebooks-and-developer-workflow/lab-09-step-2.py) | Lab 9: A data-quality check, a pricing function and the CLI | Python (Fabric notebook) |  |
| [`lab-09-step-5.sh`](09-python-notebooks-and-developer-workflow/lab-09-step-5.sh) | Lab 9: A data-quality check, a pricing function and the CLI | Shell (curl / Fabric CLI) |  |
| [`lab-09-step-6.sh`](09-python-notebooks-and-developer-workflow/lab-09-step-6.sh) | Lab 9: A data-quality check, a pricing function and the CLI | Shell (curl / Fabric CLI) |  |
| [`lab-09-step-7.sh`](09-python-notebooks-and-developer-workflow/lab-09-step-7.sh) | Lab 9: A data-quality check, a pricing function and the CLI | Shell (curl / Fabric CLI) |  |

## Chapter 10. Fabric Data Warehouse

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`10.3-loading-data-1.sql`](10-fabric-data-warehouse/10.3-loading-data-1.sql) | 10.3 Loading data | T-SQL, Fabric Data Warehouse |  |
| [`10.3-loading-data-2.sql`](10-fabric-data-warehouse/10.3-loading-data-2.sql) | 10.3 Loading data | T-SQL, Fabric Data Warehouse |  |
| [`10.3-loading-data-3.sql`](10-fabric-data-warehouse/10.3-loading-data-3.sql) | 10.3 Loading data | T-SQL, Fabric Data Warehouse |  |
| [`10.4-modeling-in-t-sql-1.sql`](10-fabric-data-warehouse/10.4-modeling-in-t-sql-1.sql) | 10.4 Modeling in T-SQL | T-SQL, Fabric Data Warehouse |  |
| [`10.4-modeling-in-t-sql-2.sql`](10-fabric-data-warehouse/10.4-modeling-in-t-sql-2.sql) | 10.4 Modeling in T-SQL | T-SQL, Fabric Data Warehouse |  |
| [`10.4-modeling-in-t-sql-3.sql`](10-fabric-data-warehouse/10.4-modeling-in-t-sql-3.sql) | 10.4 Modeling in T-SQL | T-SQL, Fabric Data Warehouse |  |
| [`10.5-time-travel-clones-snapshots-and-retention-1.sql`](10-fabric-data-warehouse/10.5-time-travel-clones-snapshots-and-retention-1.sql) | 10.5 Time travel, clones, snapshots and retention | T-SQL, Fabric Data Warehouse |  |
| [`10.5-time-travel-clones-snapshots-and-retention-2.sql`](10-fabric-data-warehouse/10.5-time-travel-clones-snapshots-and-retention-2.sql) | 10.5 Time travel, clones, snapshots and retention | T-SQL, Fabric Data Warehouse |  |
| [`10.6-performance-and-monitoring-1.sql`](10-fabric-data-warehouse/10.6-performance-and-monitoring-1.sql) | 10.6 Performance and monitoring | T-SQL, Fabric Data Warehouse |  |
| [`10.6-performance-and-monitoring-2.sql`](10-fabric-data-warehouse/10.6-performance-and-monitoring-2.sql) | 10.6 Performance and monitoring | T-SQL, Fabric Data Warehouse |  |
| [`lab-10-step-2.sql`](10-fabric-data-warehouse/lab-10-step-2.sql) | Lab 10: Harborline's finance star schema | T-SQL, Fabric Data Warehouse |  |
| [`lab-10-step-3.sql`](10-fabric-data-warehouse/lab-10-step-3.sql) | Lab 10: Harborline's finance star schema | T-SQL, Fabric Data Warehouse |  |
| [`lab-10-step-4.sql`](10-fabric-data-warehouse/lab-10-step-4.sql) | Lab 10: Harborline's finance star schema | T-SQL, Fabric Data Warehouse |  |
| [`lab-10-step-5.sql`](10-fabric-data-warehouse/lab-10-step-5.sql) | Lab 10: Harborline's finance star schema | T-SQL, Fabric Data Warehouse |  |
| [`lab-10-step-6.sql`](10-fabric-data-warehouse/lab-10-step-6.sql) | Lab 10: Harborline's finance star schema | T-SQL, Fabric Data Warehouse |  |
| [`lab-10-step-7.sql`](10-fabric-data-warehouse/lab-10-step-7.sql) | Lab 10: Harborline's finance star schema | T-SQL, Fabric Data Warehouse |  |

## Chapter 11. Fabric databases and the Database Hub

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`11.4-vector-search-and-reverse-etl.sql`](11-fabric-databases-and-the-database-hub/11.4-vector-search-and-reverse-etl.sql) | 11.4 Vector search and reverse ETL | T-SQL, SQL database in Fabric |  |
| [`lab-11-step-2.sql`](11-fabric-databases-and-the-database-hub/lab-11-step-2.sql) | Lab 11: The loyalty database in Fabric | T-SQL, SQL database in Fabric |  |
| [`lab-11-step-3.sql`](11-fabric-databases-and-the-database-hub/lab-11-step-3.sql) | Lab 11: The loyalty database in Fabric | T-SQL, SQL database in Fabric |  |
| [`lab-11-step-4.sql`](11-fabric-databases-and-the-database-hub/lab-11-step-4.sql) | Lab 11: The loyalty database in Fabric | T-SQL, SQL database in Fabric |  |
| [`lab-11-step-5.sql`](11-fabric-databases-and-the-database-hub/lab-11-step-5.sql) | Lab 11: The loyalty database in Fabric | T-SQL, SQL analytics endpoint |  |
| [`lab-11-step-6.py`](11-fabric-databases-and-the-database-hub/lab-11-step-6.py) | Lab 11: The loyalty database in Fabric | Python (Fabric notebook) |  |
| [`lab-11-step-7.sql`](11-fabric-databases-and-the-database-hub/lab-11-step-7.sql) | Lab 11: The loyalty database in Fabric | T-SQL, SQL database in Fabric |  |

## Chapter 12. Real-Time Intelligence: Eventstreams and Eventhouse

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`12.2-eventstreams.sql`](12-real-time-intelligence-eventstreams-and-eventhouse/12.2-eventstreams.sql) | 12.2 Eventstreams | Eventstream SQL operator |  |
| [`12.3-eventhouse-and-kql-databases-1.kql`](12-real-time-intelligence-eventstreams-and-eventhouse/12.3-eventhouse-and-kql-databases-1.kql) | 12.3 Eventhouse and KQL databases | KQL, KQL database |  |
| [`12.3-eventhouse-and-kql-databases-2.kql`](12-real-time-intelligence-eventstreams-and-eventhouse/12.3-eventhouse-and-kql-databases-2.kql) | 12.3 Eventhouse and KQL databases | KQL, KQL database |  |
| [`12.3-eventhouse-and-kql-databases-3.kql`](12-real-time-intelligence-eventstreams-and-eventhouse/12.3-eventhouse-and-kql-databases-3.kql) | 12.3 Eventhouse and KQL databases | KQL, KQL database |  |
| [`lab-12-step-5-1.py`](12-real-time-intelligence-eventstreams-and-eventhouse/lab-12-step-5-1.py) | Lab 12: Streaming freezer readings into Fabric | Python (Fabric notebook) | Fragment: notebook magic: run before step 5 |
| [`lab-12-step-5-2.py`](12-real-time-intelligence-eventstreams-and-eventhouse/lab-12-step-5-2.py) | Lab 12: Streaming freezer readings into Fabric | Python (Fabric notebook) |  |
| [`lab-12-step-6.kql`](12-real-time-intelligence-eventstreams-and-eventhouse/lab-12-step-6.kql) | Lab 12: Streaming freezer readings into Fabric | KQL, KQL database |  |

## Chapter 13. KQL, Real-Time Dashboards and Activator

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`13.1-kql-for-engineers-1.kql`](13-kql-real-time-dashboards-and-activator/13.1-kql-for-engineers-1.kql) | 13.1 KQL for engineers | KQL, KQL database |  |
| [`13.1-kql-for-engineers-2.kql`](13-kql-real-time-dashboards-and-activator/13.1-kql-for-engineers-2.kql) | 13.1 KQL for engineers | KQL, KQL database |  |
| [`13.1-kql-for-engineers-3.kql`](13-kql-real-time-dashboards-and-activator/13.1-kql-for-engineers-3.kql) | 13.1 KQL for engineers | KQL, KQL database |  |
| [`13.2-real-time-dashboards.kql`](13-kql-real-time-dashboards-and-activator/13.2-real-time-dashboards.kql) | 13.2 Real-Time Dashboards | KQL, KQL database |  |
| [`lab-13-step-7.py`](13-kql-real-time-dashboards-and-activator/lab-13-step-7.py) | Lab 13: The store operations dashboard and a freezer alert | Python (Fabric notebook) | Fragment: replaces the event line in the Lab 12 simulator |

## Chapter 14. Semantic models and Direct Lake

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`14.4-dax-measures-and-calculation-groups-1.dax`](14-semantic-models-and-direct-lake/14.4-dax-measures-and-calculation-groups-1.dax) | 14.4 DAX measures and calculation groups | DAX | Fragment: measures, entered one by one |
| [`14.4-dax-measures-and-calculation-groups-2.dax`](14-semantic-models-and-direct-lake/14.4-dax-measures-and-calculation-groups-2.dax) | 14.4 DAX measures and calculation groups | DAX |  |
| [`14.4-dax-measures-and-calculation-groups-3.dax`](14-semantic-models-and-direct-lake/14.4-dax-measures-and-calculation-groups-3.dax) | 14.4 DAX measures and calculation groups | DAX | Fragment: calculation items, entered one by one |
| [`14.5-models-as-code-1.tmdl`](14-semantic-models-and-direct-lake/14.5-models-as-code-1.tmdl) | 14.5 Models as code | TMDL |  |
| [`14.5-models-as-code-2.py`](14-semantic-models-and-direct-lake/14.5-models-as-code-2.py) | 14.5 Models as code | Python (Fabric notebook) |  |
| [`lab-14-step-8.dax`](14-semantic-models-and-direct-lake/lab-14-step-8.dax) | Lab 14: Harborline's sales model | DAX |  |

## Chapter 15. Power BI in Fabric

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`15.3-sharing-and-security-1.dax`](15-power-bi-in-fabric/15.3-sharing-and-security-1.dax) | 15.3 Sharing and security | DAX | Fragment: role filter expression |
| [`15.3-sharing-and-security-2.dax`](15-power-bi-in-fabric/15.3-sharing-and-security-2.dax) | 15.3 Sharing and security | DAX | Fragment: role filter expression |

## Chapter 16. Data science and machine learning

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`16.3-experiments-mlflow-and-automl.py`](16-data-science-and-machine-learning/16.3-experiments-mlflow-and-automl.py) | 16.3 Experiments, MLflow and AutoML | Python (Fabric notebook) | Fragment: needs X_train, y_train, X_test, y_test |
| [`16.4-batch-scoring-with-predict.py`](16-data-science-and-machine-learning/16.4-batch-scoring-with-predict.py) | 16.4 Batch scoring with PREDICT | Python (Fabric notebook) | Fragment: needs a features_for_tomorrow DataFrame |
| [`16.5-ai-functions-language-models-on-your-tables.py`](16-data-science-and-machine-learning/16.5-ai-functions-language-models-on-your-tables.py) | 16.5 AI functions: language models on your tables | Python (Fabric notebook) |  |
| [`lab-16-step-2.py`](16-data-science-and-machine-learning/lab-16-step-2.py) | Lab 16: A first sales forecast, end to end | Python (Fabric notebook) |  |
| [`lab-16-step-3.py`](16-data-science-and-machine-learning/lab-16-step-3.py) | Lab 16: A first sales forecast, end to end | Python (Fabric notebook) | Fragment: continues Lab 16 step 2 |
| [`lab-16-step-4.py`](16-data-science-and-machine-learning/lab-16-step-4.py) | Lab 16: A first sales forecast, end to end | Python (Fabric notebook) | Fragment: continues Lab 16 step 3 |
| [`lab-16-step-7.py`](16-data-science-and-machine-learning/lab-16-step-7.py) | Lab 16: A first sales forecast, end to end | Python (Fabric notebook) | Fragment: continues Lab 16 step 4 |

## Chapter 17. Fabric IQ: ontology, graph and data agents

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`17.3-graph-in-fabric-and-gql-1.gql`](17-fabric-iq-ontology-graph-and-data-agents/17.3-graph-in-fabric-and-gql-1.gql) | 17.3 Graph in Fabric and GQL | GQL |  |
| [`17.3-graph-in-fabric-and-gql-2.gql`](17-fabric-iq-ontology-graph-and-data-agents/17.3-graph-in-fabric-and-gql-2.gql) | 17.3 Graph in Fabric and GQL | GQL |  |
| [`17.5-agents-people-can-trust.py`](17-fabric-iq-ontology-graph-and-data-agents/17.5-agents-people-can-trust.py) | 17.5 Agents people can trust | Python (Fabric notebook) | Fragment: outline: expected answers are placeholders |
| [`lab-17-step-3.txt`](17-fabric-iq-ontology-graph-and-data-agents/lab-17-step-3.txt) | Lab 17: "Ask Harborline" | Data agent instructions |  |
| [`lab-17-step-5.kql`](17-fabric-iq-ontology-graph-and-data-agents/lab-17-step-5.kql) | Lab 17: "Ask Harborline" | KQL, KQL database |  |

## Chapter 18. Building apps and agents on Fabric

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`18.1-fabric-apps-and-rayfin.ts`](18-building-apps-and-agents-on-fabric/18.1-fabric-apps-and-rayfin.ts) | 18.1 Fabric Apps and Rayfin | TypeScript (Rayfin) |  |
| [`18.3-outside-agents-through-mcp.json`](18-building-apps-and-agents-on-fabric/18.3-outside-agents-through-mcp.json) | 18.3 Outside agents through MCP | JSON |  |

## Chapter 19. Security and governance

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`19.2-onelake-security.sql`](19-security-and-governance/19.2-onelake-security.sql) | 19.2 OneLake security | T-SQL, SQL analytics endpoint | Fragment: a row-rule predicate, entered in the OneLake security role |
| [`lab-19-step-1.py`](19-security-and-governance/lab-19-step-1.py) | Lab 19: Regional managers see only their region | Python (Fabric notebook) |  |
| [`lab-19-step-5.sql`](19-security-and-governance/lab-19-step-5.sql) | Lab 19: Regional managers see only their region | T-SQL, SQL analytics endpoint |  |

## Chapter 20. CI/CD, monitoring and cost control

| Listing | Section | Language / runs in | Note |
|---|---|---|---|
| [`20.2-automating-fabric-1.tf`](20-ci-cd-monitoring-and-cost-control/20.2-automating-fabric-1.tf) | 20.2 Automating Fabric | Terraform |  |
| [`20.2-automating-fabric-2.py`](20-ci-cd-monitoring-and-cost-control/20.2-automating-fabric-2.py) | 20.2 Automating Fabric | Python (Fabric notebook) |  |
| [`20.2-automating-fabric-3.sh`](20-ci-cd-monitoring-and-cost-control/20.2-automating-fabric-3.sh) | 20.2 Automating Fabric | Shell (curl / Fabric CLI) |  |
