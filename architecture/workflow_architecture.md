# Workflow Architecture

## Workflow Steps
1. Receive supplier pricing request
2. Extract pricing fields
3. Validate required inputs
4. Identify exceptions
5. Prompt user for missing or inconsistent details
6. Generate structured pricing payload
7. Generate supplier confirmation draft
8. Route for human review
9. Prepare downstream update artifacts
10. Log results and KPIs

## Workflow States
Received, Extracted, Validation Pending, Needs Review, Approved, Ready for Update, Completed, Exception.
