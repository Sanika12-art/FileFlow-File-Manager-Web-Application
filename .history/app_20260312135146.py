<!DOCTYPE html>
<html>
<head>
    <title>FileFlow</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>

<div class="navbar">
    FileFlow - Upload Page
</div>

<div class="container">

<h2>Upload File</h2>

<form action="/upload" method="post" enctype="multipart/form-data">
    <input type="file" name="file">
    <button type="submit">Upload</button>
</form>

<br>

<a href="/files">View Uploaded Files</a>

</div>

</body>
</html>