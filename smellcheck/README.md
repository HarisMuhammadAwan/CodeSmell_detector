# SmellCheck

SmellCheck is a command-line tool that detects code smells like meaningless names and inconsistent naming styles in Python and Java files.

## Installation

Install the required dependency:

pip install colorama

Run the tool from any directory:

smellcheck "path\to\source\folder"

Use quotes if the path contains spaces.

Example:

smellcheck "D:\Projects\MyCode"

The tool will scan `.py` and `.java` files in the folder and print file name, line number, smell type, and the name causing the issue.