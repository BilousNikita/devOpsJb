# DevOps coursework — John Bryce

Python and Bash labs from the **DevOps Engineer program at John Bryce** (Tel Aviv, 2026–2027).
Each folder is a topic from class or a homework assignment.

Most class examples in `DevOpsJb/basic` and `exercises/basic` come from the instructor's repository,
[KobyD1/vsProjects](https://github.com/KobyD1/vsProjects), and are kept here as study material.
My own practice is in `Home_studies`.

## What's inside

| Folder | Topic |
|---|---|
| [`DevOpsJb/basic`](DevOpsJb/basic) | Core Python: strings, lists, sets, dicts, slicing, loops, functions, flow control |
| [`DevOpsJb/basic/devOpsFiles`](DevOpsJb/basic/devOpsFiles) | Working with the OS: files, environment variables, `os`, `pathlib`, `shutil` |
| [`DevOpsJb/basic/bat_bash_actions`](DevOpsJb/basic/bat_bash_actions) | Running Bash and batch scripts from Python (incl. Linux via WSL), handling missing arguments and errors, checking results with `assert` |
| [`DevOpsJb/basic/boto_3_example`](DevOpsJb/basic/boto_3_example) | AWS S3 with `boto3` against a local MinIO container: buckets, objects, file upload, versioning; EC2 menu against a local mock (`moto`) |
| [`DevOpsJb/basic/yaml_training`](DevOpsJb/basic/yaml_training) | Loading application config from YAML; `lesson_22122026`: lists, quoting, `%YAML 1.2` header and boolean values (`Yes`, `off`, `NO`) |
| [`DevOpsJb/basic/oop_example`](DevOpsJb/basic/oop_example), [`data_and_product_oop`](DevOpsJb/basic/data_and_product_oop) | Object-oriented Python: classes and data models |
| [`exercises`](exercises) | Weekly class exercises and homework: `lesson_1` … `lesson_6`; `files_exec`: log and disk utilities; `exec_pre`: log search, YAML config, Linux commands via WSL |
| [`Home_studies/part_1`](Home_studies/part_1) | Self-study: input validation, email check, unit converter, timeouts |
| [`ui_testing`](ui_testing) | First steps in UI testing |

## Program curriculum

Linux administration · Git · Python scripting and automation · CI/CD · Docker · Kubernetes · Terraform · AWS · ELK Stack

New topics are added here as the course progresses.

## Run an example

```bash
pip install pyyaml
cd DevOpsJb/basic/yaml_training
python main.py
```

---

My main project: [fintracker](https://github.com/BilousNikita/fintracker) — a Python + SQLite CLI with tests and CI.
