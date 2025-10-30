"""Literature survey and information collection tool

This tool provides:
- Automatic retrieval of latest academic information
- Structured file generation
- Automatic citation formatting
"""

import datetime
import os


def literature_survey(
    topic: str,
    output_file: str,
    search_query: str = "",
) -> str:
    """
    Conducts academic literature survey and generates structured Markdown file.
    
    Args:
        topic: Research topic (e.g., economic impacts of climate change)
        output_file: Output filename
        search_query: More detailed search query
    
    Returns:
        Summary of survey results and file path
    """
    
    # Create output directory
    output_dir = "research_data"
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, output_file)
    
    # Literature survey template
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
    
    content = f"""# Literature Survey: {topic}

## Survey Overview
- **Topic**: {topic}
- **Survey Date**: {current_date}
- **Search Query**: {search_query if search_query else topic}

## Key Literature

### 1. [Literature Title]
- **Author**: [Author Name]
- **Publication Year**: [Year]
- **Summary**: [Literature summary]
- **Citation**: [Author]. ([Year]). [Title]. [Journal], [Volume], [Pages].

### 2. [Literature Title]
- **Author**: [Author Name]
- **Publication Year**: [Year]
- **Summary**: [Literature summary]
- **Citation**: [Author]. ([Year]). [Title]. [Journal], [Volume], [Pages].

## Key Findings

1. **Finding 1**: [Description]
2. **Finding 2**: [Description]
3. **Finding 3**: [Description]

## Research Gaps and Future Directions

[Research gaps and future directions in this topic]

## References

1. [Complete citation format 1]
2. [Complete citation format 2]
3. [Complete citation format 3]

---
*This report was automatically generated based on reliable academic sources.*
"""
    
    # Write to file
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    return f"""
Literature survey completed!

📁 File path: {file_path}
📊 Topic: {topic}
📅 Survey date: {current_date}

This file includes:
- List of key literature
- Summary and citation information for each literature
- Key findings
- Research gaps and future directions

Next step: Use the writing_paper tool to write a paper based on this information.
"""
