# Data Science Team - AI-Powered Data Science Crew

A sophisticated multi-agent AI system built with [CrewAI](https://crewai.com) that automates data science workflows through collaborative AI agents. This project demonstrates how AI agents can work together to plan, execute, and deliver complete data science projects from requirements to finished Jupyter notebooks.

## 🚀 Features

- **Multi-Agent Collaboration**: Two specialized AI agents work together to deliver complete data science projects
- **Automated Planning**: Data Science Manager agent creates detailed analysis plans
- **Code Generation**: Data Scientist agent generates complete, executable Jupyter notebooks
- **Self-Contained Output**: Produces ready-to-run notebooks with all necessary code and documentation
- **Custom Tools**: Built-in tools for notebook creation and execution
- **Flexible Requirements**: Accepts natural language requirements and converts them to actionable plans

## 🏗️ Architecture

The system consists of two main AI agents:

### 1. Data Science Manager
- **Role**: Senior Data Science Manager
- **Responsibility**: Analyzes high-level requirements and creates detailed execution plans
- **Output**: Comprehensive markdown plans outlining the data science workflow

### 2. Data Scientist
- **Role**: Data Scientist with Python expertise
- **Responsibility**: Implements the plan by creating complete Jupyter notebooks
- **Tools**: Custom notebook creation and execution tools
- **Output**: Self-contained, executable Jupyter notebooks

## 📋 Prerequisites

- Python >= 3.12, < 3.14
- [UV](https://docs.astral.sh/uv/) package manager
- OpenAI API key (for GPT-4o models)

## 🛠️ Installation

1. **Install UV** (if not already installed):
   ```bash
   pip install uv
   ```

2. **Clone and navigate to the project**:
   ```bash
   git clone <repository-url>
   cd data_science_team
   ```

3. **Install dependencies**:
   ```bash
   cd data_science_team
   uv sync
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root and add your OpenAI API key:
   ```bash
   OPENAI_API_KEY=your_api_key_here
   ```

## 🚀 Usage

### Basic Usage

1. **Run the crew**:
   ```bash
   cd data_science_team
   crewai run
   ```

2. **Provide requirements**: When prompted, enter your data science requirements in natural language. For example:
   ```
   Create a classification model on the Iris dataset with exploratory data analysis, data cleaning, and model evaluation
   ```

3. **Review outputs**: The system will generate:
   - A detailed plan in `output/{filename}_plan.md`
   - A complete Jupyter notebook in `output/{filename}.ipynb`
   - Execution summary in `output/data_scientist_out.md`

### Available Commands

- **Run the crew**: `crewai run`
- **Train the crew**: `crewai train <iterations> <filename>`
- **Replay execution**: `crewai replay <task_id>`
- **Test the crew**: `crewai test <iterations> <eval_llm>`

## 📁 Project Structure

```
data_science_team/
├── src/data_science_team/
│   ├── config/
│   │   ├── agents.yaml          # Agent configurations
│   │   └── tasks.yaml           # Task definitions
│   ├── tools/
│   │   └── custom_tool.py       # Custom notebook tools
│   ├── crew.py                  # Crew definition
│   └── main.py                  # Entry point
├── output/                      # Generated files
│   ├── *.ipynb                  # Generated notebooks
│   ├── *_plan.md                # Analysis plans
│   └── data_scientist_out.md    # Execution summaries
├── knowledge/                   # Knowledge base
│   └── user_preference.txt      # User preferences
└── pyproject.toml               # Project configuration
```

## 🔧 Configuration

### Agents Configuration (`config/agents.yaml`)
- Define agent roles, goals, and backstories
- Configure LLM models (default: GPT-4o)
- Set agent capabilities and constraints

### Tasks Configuration (`config/tasks.yaml`)
- Define task descriptions and expected outputs
- Configure task dependencies and context
- Set output file locations

### Custom Tools
The project includes specialized tools for notebook management:
- **CreateNotebookTool**: Generates Jupyter notebooks from JSON specifications
- **RunNotebookTool**: Executes notebooks and saves outputs

## 📊 Example Output

The system generates comprehensive data science deliverables:

1. **Analysis Plan** (`*_plan.md`):
   - Detailed workflow outline
   - EDA strategy
   - Data cleaning approach
   - Model selection rationale

2. **Jupyter Notebook** (`*.ipynb`):
   - Complete implementation
   - Self-contained code
   - Documentation and explanations
   - Ready for execution

3. **Execution Summary** (`data_scientist_out.md`):
   - Project completion status
   - Key findings and results

## 🎯 Use Cases

- **Rapid Prototyping**: Quickly generate data science notebooks from requirements
- **Educational Tool**: Learn data science workflows through AI-generated examples
- **Template Generation**: Create standardized analysis templates
- **Research Acceleration**: Automate routine data analysis tasks

## 🔍 Example Workflow

1. **Input**: "Analyze customer churn data and build a prediction model"
2. **Planning**: Data Science Manager creates detailed analysis plan
3. **Implementation**: Data Scientist generates complete notebook with:
   - Data loading and exploration
   - Feature engineering
   - Model training and evaluation
   - Visualization and insights
4. **Output**: Ready-to-run notebook with full documentation

## 🛡️ Dependencies

- **crewai[tools]**: Core CrewAI framework with tools support
- **scikit-learn**: Machine learning algorithms and utilities
- **seaborn**: Statistical data visualization
- **nbformat**: Jupyter notebook format handling
- **nbclient**: Notebook execution client

## 📚 Documentation

- [CrewAI Documentation](https://docs.crewai.com)
- [CrewAI GitHub](https://github.com/joaomdmoura/crewai)
- [Join CrewAI Discord](https://discord.com/invite/X4JWnZnxPb)

## 🙏 Acknowledgments

- Built with [CrewAI](https://crewai.com) framework
- Powered by OpenAI's GPT-4o models
