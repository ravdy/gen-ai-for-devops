#!/bin/bash
# make-infra-repo.sh: a tiny repo with a risky infra change on a feature branch
rm -rf infra-repo; mkdir infra-repo; cd infra-repo
git init -q -b main; git config user.name 'Course Learner'; git config user.email learner@example.com
printf 'resource "aws_s3_bucket" "logs" {\n  bucket = "acme-app-logs"\n}\n' > main.tf
git add .; git commit -qm "logs bucket"; git checkout -qb feature/admin-box
cp ../_feature.tf main.tf; cp ../_Dockerfile Dockerfile
git add .; git commit -qm "admin box"
