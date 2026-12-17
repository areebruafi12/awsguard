<div align="center">

# AWSGuard
### AWS guidance, activity monitoring, and security checks in one Chrome sidebar

**Chat · Autopilot · Events · Security**

[Product workflows](#product-workflows) · [S3 walkthrough](#walkthrough-create-a-private-s3-bucket) · [Architecture](#architecture) · [Run the public demo](#run-the-public-demo)

</div>

AWSGuard brings a conversational assistant, page-aware instructions, an audit-event feed, and security reviews into the AWS Management Console sidebar. Learn how to complete a task, see what changed, and understand which settings need a closer look.

## Product workflows

| Feature | What it does | Example |
| --- | --- | --- |
| **Chat** | Answers AWS questions and uses the current console context to guide the conversation. | Ask why a bucket should stay private, what a warning means, or what to check before granting access. Follow up in the same sidebar. |
| **Autopilot** | Turns a goal into a console walkthrough. Highlights relevant controls and shows what to do next as the user navigates. | Enter **Create a private S3 bucket**, select **Guide me through this**, and follow the prompts from the console home page into S3 and the bucket creation form. |
| **Events** | Reads activity from CloudTrail and surfaces events and risk signals for review. | See what action occurred, when it happened, and why it was flagged. |
| **Security** | Reviews settings that could expose data or grant more access than intended. | Review S3 public access and the scope of a bucket policy or IAM permission before granting access. Never paste secret keys into chat. |

## Walkthrough: Create a private S3 bucket

The walkthrough shows **Autopilot** beside the AWS console. The sidebar takes the goal, offers **Hierarchical**, **Multi-Agent**, and **Simple** planner modes, and displays the current step. The overlay calls out the control to use next. The recording follows the flow from the console home page to S3, then **Create bucket** and the bucket settings form. The user follows the directions in the console.

| Console screen | What the user sees |
| --- | --- |
| **Console home** | Enter the private-bucket goal in Autopilot. The first instruction directs the user to S3. |
| **S3 bucket list** | The guidance moves to the bucket creation flow as the user navigates. |
| **Create bucket form** | The overlay highlights the current field or button while the sidebar keeps the goal and step visible. |
| **Final review** | The overlay points to **Create bucket**. The user reviews the settings and decides whether to submit. |

## Architecture

```mermaid
flowchart LR
    A["AWS Management Console"] <--> B["Chrome sidebar and overlays"]
    B <--> C["FastAPI backend"]
    C --> D["Chat, guided planning, and security review"]
    E["CloudTrail activity"] --> F["Event collection and risk scoring"]
    F --> G["Redis event and profile storage"]
    G --> C
    H["Gemini and AWS documentation retrieval"] --> D
    H --> F
```

## Run the public demo

This repository currently runs the **read-only Events demo** with synthetic data. It does not sign in to AWS or run the original Chrome extension, Chat, or Autopilot.

```sh
python -m pip install -r requirements.txt
python -m uvicorn demo:app --host 127.0.0.1
```

Open [the interactive API docs](http://127.0.0.1:8000/docs). Try `GET /status`, `GET /events`, and `GET /threat-summary`. Run `python -m unittest -v` to repeat the four local demo checks. Sample risk scores are illustrative; live AWS, Redis, and Gemini are not part of this demo.

### Example event from the demo

`GET /events` returns a list of **synthetic** audit events. Here are selected fields from one record in [the sample dataset](sample_events.json):

```json
{
  "event": "UpdateTrail",
  "source": "cloudtrail.amazonaws.com",
  "domain": "Logging & Audit",
  "risk": 65,
  "anomaly": true,
  "anomaly_reason": "Unusual logging configuration change in the example."
}
```

The example shows how the feed pairs a risk score with a reason a reviewer can act on. It does not report activity from a real AWS account.
