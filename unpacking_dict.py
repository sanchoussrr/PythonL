button = {
    'width': 200,
    'text': 'Buy',

}
red_button = {
    **button,
    'color': 'red'
}
print(red_button)
print(button)

button = {
    'width': 200,
    'text': 'Buy',
}
red_button = {
    'color': 'red',
    'bool': True
}
ovr_button = {
    **button,
    **red_button
}
print(ovr_button)

button = {
    'width': 200,
    'text': 'Buy',
}
red_button = {
    'color': 'red',
    'bool': True
}
ovr_button = button | red_button
print(ovr_button)

button = {
    'width': 200,
    'text': 'Buy',
}
red_button = {
    'color': 'red',
    'bool': True
}
ovr_button = button | red_button
ovr_button = {
    **button,
    **red_button
}
print(ovr_button)

button = {
    'width': 200,
    'text': 'Buy',
}
red_button = {
    'color': 'red',
    'bool': True
}
ovr_button = {
    'name': 200,
    'emojji': '🙂'
}
bit = button | red_button | ovr_button
bit = {
    **button,
    **red_button,
    **ovr_button
}
print(bit)
