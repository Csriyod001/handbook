variable "environment" {
  type        = string
  default     = "local-dev"
  description = "Target environment name for the generated config."
}

variable "max_concurrent_requests" {
  type        = number
  default     = 8
  description = "Bounded concurrency queue limit."
}
