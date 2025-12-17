# SOFAIR tools - Sensor Observations to FAIR data

![SOFAIR logo](static/img/sofair-service.png)
![Geosas logo](static/img/logo.png)

The SOFAIR project is an interoperable middleware designed to promote and develop the OGC SensorThings standard.  It takes the form of an OGC API-compliant service integrating various functions to simplify, automate and guide the FAIRisation of temporal data. The processes are :
* Creation of a new SensorThings instance,
* Methods for configuring this instance,
* Various functions to automate or simplify the supply of data to the service,
* Connecting this service to Spatial Data Infrastructures (SDI) in terms of metadata and geographic layers,
* Automatic generation of permalinks to viewers for displaying data from this service in cartographic or time-based portals.
*


## SOFAIR tools is at the heart of an ecosystem of services and communicates with various external interoperable modules

![SOFAIR service](static/img/sofair-service.png)

![OGC](static/img/ogc.png)

### [geOrchestra](https://www.georchestra.org/)
Free, modular and interoperable Spatial Data Infrastructure providing Geoserver ans Geonetwork.

### [FROST Server](https://www.iosb.fraunhofer.de/en/projects-and-products/frost-server.html)
Open source implementation of OGC SensorThings API.

### [STEAN](https://www.iosb.fraunhofer.de/en/projects-and-products/frost-server.html)
Another open source implementation of OGC SensorThings API based on NodeJS

### [mviewer](https://mviewer.netlify.app/fr/)
Mapping portal with SensorThings extension.

### [Bulma](https://bulma.io/)
free, open source framework that provides ready-to-use frontend components that you can easily combine to build responsive web interfaces

# How to install

```python3 -m venv venv
source venv/bin/activate
git clone https://github.com/geosas/sofair-tools.git
cd sofair-tools
pip install -r requirements.txt
# for test modify app.py unquote : 
if __name__ == "__main__":
    app = create_app()
    app.run(debug=False)
python app.py 

```

For production use for example sofair-tools.wsgi with ([mod_wsgi](https://modwsgi.readthedocs.io/en/master/))