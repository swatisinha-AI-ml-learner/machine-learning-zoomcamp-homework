# Homework 9: Serverless Deep Learning (Hair Classifier)

A pre-trained hair classifier (curly vs straight) is saved as an ONNX model.
This homework runs it three ways, and checks that all three agree:

1. Directly with ONNX Runtime on my computer
2. Through the AWS Lambda handler (`lambda_function.py`), called from Python
3. Inside a Lambda-compatible Docker container

No AWS account is needed. Publishing to ECR, Lambda and API Gateway is optional
and not graded, so I did not do it for this homework.

## What the code does

```
image URL -> download -> prepare -> ONNX model -> probability of "straight" -> JSON reply
```

- **Download:** fetches the image and converts it to 3 color channels (RGB).
- **Prepare:** resize to 200x200 (bilinear), scale pixels to 0-1, normalize with the
  ImageNet mean and std, reorder to channels-first, and add a batch dimension.
  The result has shape `(1, 3, 200, 200)`. This is the same preparation as the
  PyTorch transform used when training in Module 8.
- **Model:** one float output, the probability that the hair is straight (`>= 0.5` means straight).
- **Handler:** returns `statusCode`, `headers` and a JSON `body`
  containing `straight_probability` and `straight`.
- The model is loaded once at the top of the file, so it is reused between calls.

## My answers

| Question | Answer |
|---|---|
| Q1: Output node name | `output` |
| Q2: Target size | `200x200` |
| Q3: First R value of the normalized tensor | `-1.056` |
| Q4: Local ONNX probability | `0.728` |
| Q5: Base image in the Dockerfile | `public.ecr.aws/lambda/python:3.13` |
| Q6: Probability from the container | `0.728` |

Q4 and Q6 match because both use the same model, image, preprocessing and CPU execution.
The raw probability is `0.727697`.

## Files

| File | Purpose |
|---|---|
| `lambda_function.py` | The Lambda handler (provided by the course) |
| `smoke_test.py` | Quick check that the handler runs (provided) |
| `Dockerfile` | Lambda-compatible image recipe (provided) |
| `requirements.txt` | Pinned libraries for running locally (provided) |
| `requirements-lambda.txt` | Pinned libraries for the Docker image (provided) |
| `asset_manifest.json` | URLs and SHA-256 checksums of the model and image (provided) |
| `answers.py` | Prints the answers for Q1, Q3 and Q4 (written by me) |
| `invoke_container.py` | Calls the running container and prints the Q6 answer (written by me) |
| `.dockerignore` | Keeps `.venv` out of the Docker build |

The provided files come from
`cohorts/2026/homework/09-serverless` in the
[machine-learning-zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) repo.

The model files and the sample image are **not** in this repo (the data file is about 80 MB).
Download them with the steps below.

## How to reproduce (Windows PowerShell)

Requirements: Python 3.13, and Docker Desktop for the container part.

### 1. Create the environment and install the pinned libraries

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

I call `.venv\Scripts\python.exe` directly instead of activating the environment,
because PowerShell can block `Activate.ps1`.

### 2. Download the model and the sample image

```powershell
$ProgressPreference = 'SilentlyContinue'
$PREFIX = "https://github.com/alexeygrigorev/large-datasets/releases/download/hairstyle"
Invoke-WebRequest -Uri "$PREFIX/hair_classifier_v1.onnx.data" -OutFile hair_classifier_v1.onnx.data
Invoke-WebRequest -Uri "$PREFIX/hair_classifier_v1.onnx" -OutFile hair_classifier_v1.onnx
Invoke-WebRequest -Uri "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg" -OutFile sample.jpeg
```

The `.onnx` file and the `.onnx.data` file must stay in the same folder with these exact names.

### 3. Verify the checksums

```powershell
Get-FileHash hair_classifier_v1.onnx, hair_classifier_v1.onnx.data, sample.jpeg -Algorithm SHA256
```

PowerShell prints uppercase hashes. They must match these (case does not matter):

```
hair_classifier_v1.onnx       2b1adcb51745b73609ac7efebf3b6199483a931ed6dfe35ab925978f4357c2d8
hair_classifier_v1.onnx.data  6ba88582d6098a535f918d9a56ad23800f919ad7bd5aad67e5b2bb3e289e5a7e
sample.jpeg                   6b3ae4003b5b6d54b51ee4d5fc5f183126bb1be0bf7066e5a846785fdcbfd2f5
```

### 4. Run locally

```powershell
.venv\Scripts\python.exe answers.py
.venv\Scripts\python.exe smoke_test.py
```

Expected: the input and output names, `Tensor shape: (1, 3, 200, 200)`,
`Q3: -1.056`, `Q4: 0.728`, and `{'straight_probability': 0.727697, 'straight': True}`.

The model reports its batch dimension as `s77`. This is an internal placeholder name
that means "any number of images".

### 5. Build and run the Lambda container

Start Docker Desktop and wait until it says "Engine running", then:

```powershell
docker build -t mlzoomcamp-2026-serverless .
docker run --rm -p 9000:8080 mlzoomcamp-2026-serverless
```

Leave that terminal open. In a second terminal:

```powershell
.venv\Scripts\python.exe invoke_container.py
```

Expected: a reply with `statusCode` 200 and `Q6: 0.728`.
Stop the container with Ctrl+C.

## What I learned

- A Lambda handler takes an `event` and returns a reply with `statusCode`, `headers` and `body`.
- Deployment must prepare images exactly like training did, or the predictions will be wrong.
- Checksums prove everyone uses the same model and image.
- Testing the container locally gives the same answer as running the code directly,
  so the cloud deployment adds no surprises.
- A Docker image is a recipe: pinned base image, install libraries, copy files, name the handler.

## Notes

- Python 3.13 on Windows, CPU only.
- I did not run the optional AWS deployment (ECR, Lambda from an image, API Gateway).
- The homework's `curl` example is written for Linux, so I used a small Python script
  (`invoke_container.py`) to call the container from PowerShell.
