# Attack Guide: SOAP Web Services
Tags: soap, wsdl, web service, xml soap

## Strategy
1. Look for /ws, /soap, /wsdl, /service endpoints.
2. Fetch the WSDL by appending ?wsdl to the endpoint URL.
3. Construct a SOAP XML envelope from the WSDL schema. Set raw_body and content_type="text/xml".
4. Try SQL/XXE injection inside the XML field values.
