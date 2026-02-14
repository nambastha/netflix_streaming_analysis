# Netflix Analytics Platform - Databricks Notebooks

## Overview

This repository contains a complete end-to-end OTT (Over-The-Top) streaming analytics platform implementation using Azure Databricks and the Medallion Architecture pattern. The solution processes streaming events from Azure Event Hubs, transforms data through Bronze → Silver → Gold layers, and provides real-time analytics for content performance, user engagement, and business insights.

## Architecture

### Medallion Architecture (Bronze → Silver → Gold)

```
Azure Event Hubs → Bronze Layer → Silver Layer → Gold Layer → Analytics/BI
```

- **Bronze Layer**: Raw data ingestion from streaming sources
- **Silver Layer**: Cleaned, deduplicated, and validated data
- **Gold Layer**: Business-level aggregations and analytics-ready datasets
- **Batch Processing**: Advanced analytics for churn and retention
- **Query Layer**: Business intelligence and dashboard queries

## Repository Structure

### Setup & Configuration
- **`adls_mount.ipynb`** - Azure Data Lake Storage mounting configuration for Bronze, Silver, and Gold containers

### Bronze Layer (Raw Ingestion)
- **`01_BRONZE_Ingestion.ipynb`** - Streaming ingestion from Azure Event Hubs to Bronze layer with Auto Loader

### Silver Layer (Data Cleaning & Transformation)
- **`02_SILVER_Cleaned_Events.ipynb`** - Event data cleaning, deduplication, and validation
- **`03_SILVER_Sessions.ipynb`** - Session aggregation and user activity tracking

### Gold Layer (Business Analytics)
- **`04_GOLD_Content_Performance.ipynb`** - Content-level metrics (views, engagement, completion rates)
- **`05_GOLD_User_Engagement.ipynb`** - User engagement patterns and behavior analysis
- **`06_GOLD_Technical_Quality.ipynb`** - Streaming quality metrics (buffering, errors, bitrate)
- **`07_GOLD_Concurrent_Viewers.ipynb`** - Real-time concurrent viewership tracking
- **`08_GOLD_Device_Analytics.ipynb`** - Device type and platform analytics
- **`09_GOLD_Geographic_Analytics.ipynb`** - Geographic distribution and regional insights
- **`10_GOLD_Trending_Content.ipynb`** - Trending content identification and ranking

### Batch Processing Layer
- **`11_BATCH_Churn_Analysis.ipynb`** - User churn prediction and analysis
- **`12_BATCH_Retention_Cohorts.ipynb`** - Cohort-based retention analysis

### Query & Dashboard Layer
- **`13_QUERIES_Real_Time_Dashboard.ipynb`** - Real-time dashboard queries for live monitoring
- **`14_QUERIES_Business_Analytics.ipynb`** - Comprehensive business analytics queries

## Technology Stack

- **Cloud Platform**: Microsoft Azure
- **Data Processing**: Azure Databricks (Apache Spark)
- **Streaming Ingestion**: Azure Event Hubs
- **Storage**: Azure Data Lake Storage Gen2 (ADLS)
- **Architecture Pattern**: Medallion Architecture
- **Languages**: PySpark, SQL
- **Processing Modes**: Structured Streaming, Batch Processing

## Prerequisites

### Azure Resources Required
1. Azure Databricks workspace
2. Azure Event Hubs namespace and hub
3. Azure Data Lake Storage Gen2 account with containers:
   - `bronze` - Raw streaming data
   - `silver` - Cleaned and validated data
   - `gold` - Business-ready aggregations
   - `checkpoints` - Streaming checkpoints

### Databricks Cluster Requirements
- **Runtime**: Databricks Runtime 11.3 LTS or higher
- **Worker Type**: Standard_DS3_v2 or higher
- **Autoscaling**: Enabled (2-8 workers recommended)
- **Spark Config**:
  ```
  spark.sql.adaptive.enabled true
  spark.sql.adaptive.coalescePartitions.enabled true
  ```

## Setup Instructions

### 1. Storage Configuration

First, run the storage mounting notebook:

```bash
adls_mount.ipynb
```

This will:
- Mount ADLS containers to Databricks File System (DBFS)
- Configure access credentials
- Set up mount points at `/mnt/bronze`, `/mnt/silver`, `/mnt/gold`, `/mnt/checkpoints`

**Important**: Update the `storage_key` variable with your actual Azure Storage account key.

### 2. Event Hubs Configuration

Update the Event Hubs connection details in `01_BRONZE_Ingestion.ipynb`:
- Event Hubs namespace
- Event Hub name
- Shared Access Policy key

### 3. Execution Order

#### Initial Setup (One-time)
1. `adls_mount.ipynb` - Configure storage mounts

#### Continuous Streaming Pipelines (Keep Running)
2. `01_BRONZE_Ingestion.ipynb` - Start streaming ingestion
3. `02_SILVER_Cleaned_Events.ipynb` - Start event cleaning
4. `03_SILVER_Sessions.ipynb` - Start session processing
5. `04_GOLD_Content_Performance.ipynb` - Start content aggregations
6. `05_GOLD_User_Engagement.ipynb` - Start engagement tracking
7. `06_GOLD_Technical_Quality.ipynb` - Start quality monitoring
8. `07_GOLD_Concurrent_Viewers.ipynb` - Start viewer tracking
9. `08_GOLD_Device_Analytics.ipynb` - Start device analytics
10. `09_GOLD_Geographic_Analytics.ipynb` - Start geo analytics
11. `10_GOLD_Trending_Content.ipynb` - Start trending analysis

#### Batch Jobs (Schedule Daily/Hourly)
12. `11_BATCH_Churn_Analysis.ipynb` - Run churn analysis
13. `12_BATCH_Retention_Cohorts.ipynb` - Run retention analysis

#### Query Notebooks (On-Demand or Dashboard Refresh)
14. `13_QUERIES_Real_Time_Dashboard.ipynb` - Query real-time metrics
15. `14_QUERIES_Business_Analytics.ipynb` - Query business insights

## Key Features

### Real-Time Processing
- Sub-second latency from event to insight
- Structured Streaming with checkpointing
- Exactly-once processing semantics
- Auto-scaling based on throughput

### Data Quality
- Deduplication based on event_id
- Schema validation and enforcement
- Null handling and data cleansing
- Timestamp consistency checks

### Analytics Capabilities
- Content performance tracking (views, completion rates, engagement)
- User behavior analysis (session duration, interaction patterns)
- Technical quality monitoring (buffering ratio, error rates, bitrate)
- Geographic insights (regional performance, CDN effectiveness)
- Device analytics (platform distribution, device performance)
- Churn prediction and retention cohorts
- Trending content identification

### Scalability
- Partitioned storage by date/hour
- Optimized file formats (Delta Lake)
- Incremental processing
- Adaptive query execution

## Monitoring & Operations

### Health Checks
- Monitor streaming query status in Databricks UI
- Check checkpoint directories for progress
- Review Spark UI for performance metrics
- Set up alerts for failed streaming queries

### Performance Optimization
- Adjust `trigger(processingTime='...')` based on latency requirements
- Monitor shuffle operations and partition counts
- Use Z-ordering for frequently queried columns
- Enable Auto Optimize and Auto Compaction on Delta tables

### Troubleshooting

**Streaming Query Fails**
- Check Event Hubs connectivity and credentials
- Verify checkpoint directory permissions
- Review error logs in Databricks console

**Slow Processing**
- Increase cluster size or enable autoscaling
- Optimize partition sizes (aim for 128MB-1GB per file)
- Review shuffle operations in Spark UI

**Data Quality Issues**
- Check source data schema in Bronze layer
- Review validation logic in Silver notebooks
- Verify timestamp parsing and time zones

## Data Schema

### Bronze Layer (Raw Events)
```
- event_id: string
- user_id: string
- content_id: string
- event_type: string (play, pause, stop, seek, buffer, error)
- timestamp: timestamp
- device_type: string
- platform: string
- location: string
- bitrate: long
- buffer_duration: long
- error_code: string
- session_id: string
```

### Silver Layer (Cleaned Events)
```
- event_id: string (deduplicated)
- user_id: string (validated)
- content_id: string
- event_type: string
- event_timestamp: timestamp (corrected)
- device_type: string
- platform: string
- country: string
- city: string
- bitrate: long
- buffer_duration_ms: long
- error_code: string
- session_id: string
- processing_timestamp: timestamp
```

### Gold Layer Examples

**Content Performance**
```
- content_id: string
- total_views: long
- unique_viewers: long
- avg_watch_duration: double
- completion_rate: double
- engagement_score: double
- date: date
```

**User Engagement**
```
- user_id: string
- session_count: long
- total_watch_time: long
- avg_session_duration: double
- content_diversity: long
- last_active: timestamp
- engagement_level: string
```

## Production Deployment

### Job Scheduling
Convert notebooks to Databricks Jobs:
1. Create a Databricks Job for each streaming notebook
2. Set retry policies and timeout configurations
3. Configure alerting for job failures
4. Set up log aggregation and monitoring

### CI/CD Integration
- Use Databricks CLI or REST API for deployment
- Version control notebooks in Git
- Implement automated testing for transformations
- Use separate dev/staging/prod workspaces

### Security Best Practices
- Use Azure Key Vault for secrets management
- Implement RBAC for Databricks workspace access
- Enable encryption at rest and in transit
- Use managed identities for Azure service authentication
- Implement network isolation with VNet injection

## Cost Optimization

- Use spot instances for non-critical workloads
- Enable auto-termination for interactive clusters
- Optimize data partitioning to reduce scans
- Use Delta Lake caching for frequently accessed data
- Monitor DBU consumption and set budget alerts
- Right-size cluster configurations based on workload

## Support & Maintenance

### Regular Maintenance Tasks
- Optimize Delta tables weekly: `OPTIMIZE table_name ZORDER BY (common_query_columns)`
- Vacuum old data: `VACUUM table_name RETAIN 168 HOURS` (7 days)
- Review and update checkpoint locations
- Monitor storage growth and implement retention policies

### Backup & Recovery
- Enable Delta Lake time travel for data recovery
- Backup checkpoint directories regularly
- Document recovery procedures
- Test disaster recovery scenarios

## Performance Benchmarks

Expected throughput (with Standard_DS3_v2 x 4 workers):
- **Bronze Ingestion**: 10,000-50,000 events/second
- **Silver Processing**: 5,000-20,000 events/second
- **Gold Aggregations**: 1,000-10,000 events/second
- **End-to-End Latency**: < 30 seconds (p95)

## Contributing

When adding new notebooks or modifying existing ones:
1. Follow the Medallion architecture pattern
2. Include proper error handling and logging
3. Document schema changes
4. Test with sample data before production deployment
5. Update this README with new features