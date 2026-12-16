document.querySelector('.get-year').textContent = new Date().getFullYear();

document.querySelector('.js-year').textContent = new Date().toLocaleDateString("en-US",{weekday:"long",month:"long",day:"numeric",year:"numeric"})