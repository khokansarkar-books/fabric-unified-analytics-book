from azure.identity import DefaultAzureCredential
from azure.storage.filedatalake import DataLakeServiceClient

service = DataLakeServiceClient(
    account_url="https://onelake.dfs.fabric.microsoft.com",
    credential=DefaultAzureCredential(),
)
workspace = service.get_file_system_client("Harborline-Dev")

for path in workspace.get_paths(path="hl_bronze.Lakehouse/Tables", recursive=False):
    print(path.name)
