# Harborline workspaces (section 20.2). The provider and variable blocks are added
# so the file is complete; see ERRATA.md.

terraform {
  required_providers {
    fabric = {
      source = "microsoft/fabric"
    }
  }
}

provider "fabric" {}

variable "capacity_id" {
  type        = string
  description = "ID of the Fabric capacity for the workspace"
}

resource "fabric_workspace" "test" {
  display_name = "Harborline-Test"
  description  = "Test stage for the Harborline data platform"
  capacity_id  = var.capacity_id
}
