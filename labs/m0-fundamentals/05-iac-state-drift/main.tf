# Zero-Cloud OpenTofu Lab: Practice plan, apply, terraform.tfstate inspection, and Drift Detection
resource "local_file" "platform_config" {
  filename = "${path.module}/generated/platform-config.json"
  content = jsonencode({
    environment             = var.environment
    namespace               = "ai-platform"
    max_concurrent_requests = var.max_concurrent_requests
    hf_home                 = "/cache/huggingface"
    managed_by              = "opentofu"
  })
}
