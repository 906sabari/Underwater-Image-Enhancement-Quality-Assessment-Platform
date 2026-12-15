function ImageUpload({ file, inputPreview, onFileChange, onProcess, loading }) {
  const handleChange = (e) => {
    const selected = e.target.files?.[0];
    if (selected) onFileChange(selected);

    // so the same file can be picked again
    e.target.value = "";
  };

  return (
    <section className="upload-card">
      <div className="upload-header">
        <div>
          <h2>Upload Underwater Image</h2>
          <p>Select an image for enhancement and quality analysis.</p>
        </div>
        <span className="step-label">STEP 01</span>
      </div>

      <label className="upload-area">
        {inputPreview ? (
          <img src={inputPreview} alt="Input preview" className="upload-preview" />
        ) : (
          <>
            <div className="upload-icon">☁️</div>
            <h3>Choose an image to upload</h3>
            <p>PNG, JPG, JPEG or WEBP</p>
          </>
        )}

        <input
          type="file"
          accept=".png,.jpg,.jpeg,.webp,image/png,image/jpeg,image/webp"
          onChange={handleChange}
          hidden
          disabled={loading}
        />

        <span className="browse-button">Browse Image</span>
      </label>

      {file && (
        <div className="file-details">
          <span>📄 {file.name}</span>
          <span>{(file.size / 1024).toFixed(2)} KB</span>
        </div>
      )}

      <button
        className="process-button"
        onClick={onProcess}
        disabled={!file || loading}
      >
        {loading ? "Processing..." : "Run Enhancement →"}
      </button>
    </section>
  );
}

export default ImageUpload;