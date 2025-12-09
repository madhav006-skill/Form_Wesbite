$(function(){
  const $form = $('#appForm');
  const $btn = $('#submitBtn');
  const $msg = $('#formMessage');

  $form.on('submit', function(e){
    const first = $.trim($('[name=first_name]').val());
    const email = $.trim($('[name=email]').val());
    if(!first){
      e.preventDefault();
      $msg.text('Please enter first name.').css('color', 'crimson');
      $('[name=first_name]').focus();
      return;
    }
    if(!email){
      e.preventDefault();
      $msg.text('Please enter an email.').css('color', 'crimson');
      $('[name=email]').focus();
      return;
    }
    $btn.text('Submitting...').prop('disabled', true);
    $msg.text('Submitting application...');
  });

  $form.on('reset', function(){
    $msg.text('');
    $btn.text('Submit Application').prop('disabled', false);
  });
});
