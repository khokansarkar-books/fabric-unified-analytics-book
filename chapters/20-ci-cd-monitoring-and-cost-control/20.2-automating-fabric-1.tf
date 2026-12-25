resource "fabric_workspace" "test" {
  display_name = "Harborline-Test"
  description  = "Test stage for the Harborline data platform"
  capacity_id  = var.capacity_id
}
