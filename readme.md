# Deep Research

An AI-powered research assistant that automatically plans searches, gathers information from the web, synthesizes findings into comprehensive reports, and emails the results.

## Overview

Deep Research uses a multi-agent architecture to conduct thorough research on any topic. The system breaks down complex queries into multiple search terms, performs parallel web searches, synthesizes the findings into a detailed report, and sends the report via email.

## Features

- **Intelligent Search Planning**: Automatically generates multiple relevant search queries from a single research question
- **Parallel Web Search**: Performs multiple web searches concurrently for faster results
- **AI-Powered Synthesis**: Generates comprehensive 1000+ word reports from search results
- **Automated Email Delivery**: Sends formatted HTML email reports with subject lines
- **Interactive Web UI**: User-friendly Gradio interface for submitting research queries
- **Trace Monitoring**: OpenAI trace integration for debugging and monitoring

## Architecture

The application uses a multi-agent system with specialized roles:

- **Planner Agent**: Generates strategic search queries from the main research question
- **Search Agent**: Performs web searches and summarizes results concisely
- **Writer Agent**: Synthesizes search results into detailed markdown reports
- **Email Agent**: Converts reports to HTML and sends via email
- **Research Manager**: Orchestrates the entire research workflow

## Prerequisites

- Python 3.8+
- OpenAI API access (for GPT-4o-mini)
- SendGrid API key (for email functionality)
- Web search tool access (configured through agents library)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd deep-research
```

2. Install required dependencies:
```bash
pip install gradio python-dotenv sendgrid pydantic click
pip install agents  # OpenAI agents library
```

3. Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
SENDGRID_API_KEY=your_sendgrid_api_key_here
```

4. Update email configuration in `email_agent.py`:
   - Change `from_email` to your verified SendGrid sender email
   - Change `to_email` to your recipient email address

## Usage

### Running the Application

Start the Gradio web interface:

```bash
python deep_research.py
```

The application will automatically open in your default browser at `http://localhost:7860`.

### Using the Interface

1. Enter your research query in the text box (e.g., "Impact of artificial intelligence on healthcare")
2. Click "Run" or press Enter
3. Monitor the progress through status updates
4. View the generated report in the interface
5. Check your email for the formatted HTML report

### Programmatic Usage

You can also use the ResearchManager directly in your code:

```python
from research_manager import ResearchManager
import asyncio

async def main():
    manager = ResearchManager()
    async for update in manager.run("Your research query here"):
        print(update)

asyncio.run(main())
```

## Configuration

### Number of Searches

Modify the `HOW_MANY_SEARCHES` constant in `planner_agent.py` to change how many parallel searches are performed:

```python
HOW_MANY_SEARCHES = 3  # Default is 3
```

### Model Selection

All agents use `gpt-4o-mini` by default. You can change the model in each agent file:

```python
model="gpt-4o"  # For more powerful model
```

### Search Context Size

Adjust search depth in `search_agent.py`:

```python
WebSearchTool(search_context_size="high")  # Options: low, medium, high
```

## Project Structure

```
.
├── deep_research.py       # Main application with Gradio UI
├── research_manager.py    # Orchestrates the research workflow
├── planner_agent.py       # Plans search queries
├── search_agent.py        # Performs web searches
├── writer_agent.py        # Generates final reports
├── email_agent.py         # Sends email reports
├── .env                   # Environment variables (create this)
└── README.md             # This file
```

## How It Works

1. **Planning Phase**: The planner agent analyzes your query and generates 3 strategic search terms
2. **Search Phase**: Multiple search agents perform parallel web searches and create concise summaries
3. **Writing Phase**: The writer agent synthesizes all search results into a comprehensive report (1000+ words)
4. **Email Phase**: The email agent formats the report as HTML and sends it via SendGrid
5. **Completion**: The final report is displayed in the UI and sent to your email

## Report Output

Generated reports include:

- **Short Summary**: 2-3 sentence overview of findings
- **Detailed Report**: 5-10 pages of markdown content (1000+ words)
- **Follow-up Questions**: Suggested topics for further research

## Monitoring and Debugging

Each research session generates a trace ID that can be viewed on the OpenAI platform:

```
View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}
```

Use this to debug agent interactions and monitor performance.

## Error Handling

- Failed searches are gracefully skipped (won't block the entire process)
- All search tasks run with timeout protection
- Email sending errors are logged but won't crash the application

## Troubleshooting

- Ensure all API keys are properly set in the `.env` file
- Verify your SendGrid sender email is verified in your SendGrid account
- Check that you have sufficient OpenAI API credits
- If searches fail, check your internet connection and web search tool configuration

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

[Add your license here]

## Acknowledgments

- Built with OpenAI's Agents framework
- Uses SendGrid for email delivery
- Gradio for the web interface

## Support

For issues and questions, please open an issue on the GitHub repository.