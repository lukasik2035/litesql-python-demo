*** Settings ***
Library   RequestsLibrary
Resource    test_resources.robot


*** Test Cases ***
GET response from google
    ${response}=  GET  ${URL}  params=query=ciao  expected_status=200
    Log To Console   ${response}

*** Keywords ***