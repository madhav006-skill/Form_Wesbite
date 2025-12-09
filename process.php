<?php
function e($v){
    return htmlspecialchars(trim($v ?? ''), ENT_QUOTES, 'UTF-8');
}

$first = e($_POST['first_name'] ?? '');
$last  = e($_POST['last_name'] ?? '');
$email = e($_POST['email'] ?? '');
$phone = e($_POST['phone'] ?? '');
$dob   = e($_POST['dob'] ?? '');
$gender= e($_POST['gender'] ?? '');
$addr  = nl2br(e($_POST['address'] ?? ''));
$course= e($_POST['course'] ?? '');
$batch = e($_POST['batch'] ?? '');

$errors = [];
if(!$first) $errors[] = "First name is required.";
if(!$email) $errors[] = "Email is required.";
?>
<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <title>Application Submitted</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <main class="container">
    <?php if(!empty($errors)): ?>
      <h2 style='color:red;'>Submission failed</h2>
      <ul>
        <?php foreach($errors as $err): ?>
          <li><?= $err ?></li>
        <?php endforeach; ?>
      </ul>
      <a href="index.html">Go back</a>
    <?php else: ?>
      <h2 style='color:#2b7cff;'>Application Submitted</h2>
      <p><strong>Name:</strong> <?= $first . ' ' . $last ?></p>
      <p><strong>Email:</strong> <?= $email ?></p>
      <p><strong>Phone:</strong> <?= $phone ?></p>
      <p><strong>DOB:</strong> <?= $dob ?></p>
      <p><strong>Gender:</strong> <?= $gender ?></p>
      <p><strong>Course / Batch:</strong> <?= $course . ' — ' . $batch ?></p>
      <p><strong>Address:</strong><br><?= $addr ?></p>
      <button onclick="window.print()">Print</button>
      <br><br>
      <a href="index.html">Submit another</a>
    <?php endif; ?>
  </main>
</body>
</html>
