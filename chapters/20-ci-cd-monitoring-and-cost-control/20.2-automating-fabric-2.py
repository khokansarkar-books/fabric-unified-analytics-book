# release.py  - run by the CI/CD pipeline after a merge to main
from fabric_cicd import FabricWorkspace, publish_all_items, unpublish_all_orphan_items

target = FabricWorkspace(
    workspace_id="<Harborline-Test workspace ID>",
    environment="TEST",
    repository_directory="./workspace",
    item_type_in_scope=["Notebook", "DataPipeline", "Environment", "SemanticModel", "Report"],
)

publish_all_items(target)
unpublish_all_orphan_items(target)   # removes items deleted from Git
