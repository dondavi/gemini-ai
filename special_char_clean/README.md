# Remove Special Characters

This Python script removes special characters from all files in a specified input folder and saves the modified files to an output folder.

## Prerequisites

- Python 3.x

## How to Use

1.  **Clone the repository or download the files.**

2.  **Create an `input` folder and add some files to it.**

    ```bash
    mkdir input
    echo "This is a test file with special characters: !@#$%^&*()" > input/test.txt
    ```

3.  **Run the script:**

    ```bash
    python main.py input output
    ```

    This will create an `output` folder with the modified files.

4.  **Verify the output:**

    ```bash
    cat output/test.txt
    ```

    The output should be:

    ```
    This is a test file with special characters
    ```

## Running Tests

To run the unit tests, execute the following command:

```bash
python test_main.py
```
