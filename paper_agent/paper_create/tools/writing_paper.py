"""Paper structuring and writing tool

This tool provides:
- Automatic writing in appropriate paper format
- Ensuring consistency between sections
"""

from typing import List
import datetime
import os


def writing_paper(
    title: str,
    topic: str,
    sections: List[str],
    output_file: str = "paper_draft.md",
    abstract_length: int = 150,
) -> str:
    """
    Creates academic paper outline and structure.
    
    Args:
        title: Paper title
        topic: Paper topic
        sections: List of sections to include
        output_file: Output filename
        abstract_length: Target word count for abstract
    
    Returns:
        Information about created paper draft
    """
    
    # Create output directory
    output_dir = "drafts"
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, output_file)
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
    
    # Create paper template
    content = f"""# {title}

**Author**: [Author Name]  
**Affiliation**: [Institution]  
**Date**: {current_date}

---

## Abstract

[Write abstract here in approximately {abstract_length} words. Briefly state the background, purpose, method, main findings, and conclusions of the research.]

---
"""
    
    # Section templates
    section_templates = {
        "Introduction": """
## Introduction

### Background
[Explain the background and context of the research.]

### Research Purpose
[Clearly state the main purpose of this research.]

### Research Hypothesis
[State the hypothesis to be tested.]

### Paper Structure
[Briefly explain the overview of each section.]
""",
        "Literature Review": """
## Literature Review

### Overview of Prior Research
[Review relevant prior research.]

### Theoretical Framework
[Explain the theoretical framework to be used.]

### Research Gap
[Clarify the shortcomings in existing research and the contribution of this research.]
""",
        "Methodology": """
## Methodology

### Research Design
[Explain the research approach and design.]

### Data Collection
[Detail the data collection methods.]

### Analysis Methods
[Explain the analysis methods to be used and the reasons.]

### Ethical Considerations
[State ethical considerations in the research.]
""",
        "Results": """
## Results

### Descriptive Statistics
[Present descriptive statistics of the data.]

### Key Findings
[Report the main findings of the research.]

### Additional Analysis
[Report additional analysis results as needed.]
""",
        "Discussion": """
## Discussion

### Interpretation of Findings
[Discuss the interpretation and meaning of the results.]

### Theoretical Contribution
[Explain the theoretical contribution of this research.]

### Practical Implications
[Discuss applicability to practice.]

### Limitations
[Recognize and explain the limitations of the research.]
""",
        "Conclusion": """
## Conclusion

### Summary
[Summarize the main findings of the research.]

### Future Research Directions
[Propose future research directions.]
""",
        "References": """
## References

[List references here.]

1. [Author]. ([Year]). [Title]. [Journal], [Volume], [Pages].
2. [Author]. ([Year]). [Title]. [Journal], [Volume], [Pages].
"""
    }
    
    # Add specified sections
    for section in sections:
        if section in section_templates:
            content += section_templates[section]
        else:
            content += f"""
## {section}

[Describe the content of this section here.]
"""
    
    # Write to file
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    return f"""
Paper draft created!

📁 File path: {file_path}
📝 Title: {title}
📋 Number of sections: {len(sections)}
📅 Creation date: {current_date}

Included sections:
{', '.join(sections)}

Next steps: 
1. Review the file and fill in content for each section
2. Use the ai_improvement tool to improve the writing
"""
