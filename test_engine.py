from engine import generate_embedding, read_file
import numpy as np

# Just checking if the embedding function returns something we can use
def test_generate_embedding():
    text = "Machine learning engineer with experience in Python and TensorFlow."
    embedding = generate_embedding(text)
    assert isinstance(embedding, (list, np.ndarray))
    assert len(embedding) > 0  # Should not be empty

# Making sure that text is properly extracted from a simple text file
def test_read_text_file(tmp_path):
    sample_resume = tmp_path / "resume.txt"
    sample_resume.write_text("John Doe - Skilled in Python, ML, and data analysis.")

    with open(sample_resume, "rb") as file:
        file.name = "resume.txt"  # Needed for read_file function
        text = read_file(file)
        assert "Python" in text
        assert "data analysis" in text
