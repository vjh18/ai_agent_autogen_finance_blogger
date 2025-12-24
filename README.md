# Multi-Agent Finance Blogger

[Disclaimer](DISCLAIMER.md)

An AI-powered finance blogger that generates insightful blog posts about stock market performance using AutoGen and
Google's Gemini model.

## Technical Overview

This project demonstrates a multi-agent system using AutoGen, where different AI agents collaborate to analyze financial
data and generate blog posts. Here's a breakdown of each agent's role and how they interact:

### 1. Writer Agent

- **Role**: The creative force behind the blog content
- **Capabilities**:
    - Suggests tool call `write_to_file` operations to the User Proxy Agent

### 2. Assistant Agent

- **Role**: The analytical brain of the operation
- **Capabilities**:
    - Suggests tool call `cal_ytd_return` operations to the User Proxy Agent
    - Determines when the conversation should terminate

### 3. User Proxy Agent

- **Role**: The orchestrator and executor
- **Capabilities**:
    - Executes registered functions on behalf of other agents
    - Performs financial calculations (e.g., YTD returns)
    - Generates engaging, well-structured finance blog posts
    - Terminate the conversation when tasks are complete

### How They Work Together

1. The User Proxy initiates the conversation with an engaging question.
2. The Assistant Agent processes the request, suggesting any necessary calculations.
3. The Writer Agent suggests tools based on the analysis.
4. The User Proxy handles function execution, calculating and writing.
5. The GroupChatManager coordinates the conversation flow.
6. The process continues until the task is complete, at which point the Assistant Agent signals termination.

## Research Applications

This project serves as a practical demonstration of:
- Multi-agent group chat function in Autogen
- Specialized agents collaborating to solve complex tasks that are challenging for a single agent

## Getting Started

1. Install dependencies using `uv`:
   ```bash
   uv sync
   ```
   
2. Create a `.env` file and configure your environment variables
   > GEMINI_API_KEY="YOUR_GEMINI_API_KEY"

3. Run the example script:
    ```bash
    uv run -m agent.autogen.finance_blogger
    ```

4. Open the `blog_post.md` file to view the generated blog post.

## Future Work

[TODO](TODO.md)