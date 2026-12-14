resource "aws_db_instance" "db" {
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  allocated_storage = 20
  db_name           = "app"
  username          = "admin"
  password          = var.db_password
  skip_final_snapshot = true
}
