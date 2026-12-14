output "config_file_path" {
  value       = local_file.platform_config.filename
  description = "Path to the OpenTofu-managed local configuration file."
}

output "config_content_sha256" {
  value       = local_file.platform_config.content_sha256
  description = "Content SHA-256 tracked inside terraform.tfstate for drift detection."
}
