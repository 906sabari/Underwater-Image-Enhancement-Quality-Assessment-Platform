function ImageComparison({ inputPreview, algorithms = {}, getImageUrl }) {
  return (
    <div className="comparison-grid">
      <div className="image-card">
        <div className="image-card-header">
          <h3>Input Image</h3>
          <span className="tag input-tag">Original</span>
        </div>
        <img src={inputPreview} alt="Original underwater image" className="result-image" />
      </div>

      {Object.entries(algorithms).map(([name, data]) => (
        <div className="image-card" key={name}>
          <div className="image-card-header">
            <h3>{name}</h3>
            <span className="tag output-tag">Enhanced</span>
          </div>
          <img
            src={getImageUrl(data.image_url)}
            alt={`${name} output`}
            className="result-image"
          />
        </div>
      ))}
    </div>
  );
}

export default ImageComparison;