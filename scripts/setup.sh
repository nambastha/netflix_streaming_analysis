# Login
#az login

# Set subscription (if you have multiple)
#az account set --subscription "your-subscription-id"

# Resource Group
az group create \
  --name rg-ott-analytics \
  --location southeastasia

# Storage Account (ADLS Gen2) - Basic
az storage account create \
  --name ottlakehouse01 \
  --resource-group rg-ott-analytics \
  --location southeastasia \
  --sku Standard_LRS \
  --kind StorageV2 \
  --enable-hierarchical-namespace true

# Get storage account key (save this)
STORAGE_KEY=$(az storage account keys list \
  --account-name ottlakehouse01 \
  --resource-group rg-ott-analytics \
  --query '[0].value' -o tsv)

echo "Storage Key: $STORAGE_KEY"

# Create containers
az storage container create \
  --name bronze \
  --account-name ottlakehouse01 \
  --account-key $STORAGE_KEY

az storage container create \
  --name silver \
  --account-name ottlakehouse01 \
  --account-key $STORAGE_KEY

az storage container create \
  --name gold \
  --account-name ottlakehouse01 \
  --account-key $STORAGE_KEY

az storage container create \
  --name checkpoints \
  --account-name ottlakehouse01 \
  --account-key $STORAGE_KEY


# Delete the Basic namespace
az eventhubs namespace delete \
  --name ott-events-ns01 \
  --resource-group rg-ott-analytics

# Create Standard namespace (supports up to 7 days retention)
az eventhubs namespace create \
  --name ott-events-ns01 \
  --resource-group rg-ott-analytics \
  --location eastus \
  --sku Standard

# Now create the Event Hub (will use 1 day by default)
az eventhubs eventhub create \
  --name clickstream \
  --namespace-name ott-events-ns01 \
  --resource-group rg-ott-analytics \
  --partition-count 2

# Get Event Hub connection string (save this)
EH_CONN=$(az eventhubs namespace authorization-rule keys list \
  --resource-group rg-ott-analytics \
  --namespace-name ott-events-ns01 \
  --name RootManageSharedAccessKey \
  --query primaryConnectionString -o tsv)

echo "Event Hub Connection String: $EH_CONN"

# Databricks - Standard tier
az databricks workspace create \
  --name ott-databricks \
  --resource-group rg-ott-analytics \
  --location southeastasia \
  --sku standard