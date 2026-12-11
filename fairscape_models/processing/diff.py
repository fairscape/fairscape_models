
import pyoxigraph
from fairscape_models.rocrate import ROCrateV1_2
import pathlib
import json
from pyld import jsonld

SERIALIZER_CONTEXT= {
	'@vocab': 'https://schema.org/',
	'evi': 'https://w3id.org/EVI#',
	'rai': 'http://mlcommons.org/croissant/RAI/',
	'prov': 'http://www.w3.org/ns/prov#',
	'usedSoftware': {'@id': 'https://w3id.org/EVI#usedSoftware', '@type': '@id'},
	'usedDataset': {'@id': 'https://w3id.org/EVI#usedDataset', '@type': '@id'},
	'generatedBy': {'@id': 'https://w3id.org/EVI#generatedBy', '@type': '@id'},
	'generated': {'@id': 'https://w3id.org/EVI#generated', '@type': '@id'},
	'annotates': {'@id': 'https://w3id.org/EVI#annotates', '@type': '@id'},
	'hasDistribution': {'@id': 'https://w3id.org/EVI#hasDistribution',
	'@type': '@id'}
}

def serialize_query(query_results) -> dict | None:
	jsonld_bytes = pyoxigraph.serialize(
		query_results,
		format=pyoxigraph.RdfFormat.JSON_LD,
	)

	if jsonld_bytes:
		results_json = json.loads(jsonld_bytes)
		compacted = jsonld.compact(
			results_json, 
			ctx=SERIALIZER_CONTEXT
			)
		return compacted

	else:
		return None

class ROCrateDiff:
	def __init__(
		self, 
		newROCrate: pathlib.Path, 
		oldROCrate: pathlib.Path, 
	):
		self.new_path = newROCrate
		self.old_path = oldROCrate
		self.old_graph = pyoxigraph.NamedNode("https://example.org/old_graph")
		self.new_graph = pyoxigraph.NamedNode("https://example.org/new_graph")
		self.graphStore = pyoxigraph.Store()

	def load(self):

		with self.old_path.open("r") as jsonfile:
			#old_rocrate_json = json.load(jsonfile)
			old_rocrate_str = jsonfile.read()


		with self.new_path.open("r") as jsonfile:
			#old_rocrate_json = json.load(jsonfile)
			new_rocrate_str = jsonfile.read()

		old_rocrate_str = old_rocrate_str.replace("ark:59853/", "https://n2t.net/ark:59853/")
		new_rocrate_str = new_rocrate_str.replace("ark:59853/", "https://n2t.net/ark:59853/")

		self.store.bulk_load(
			input=old_rocrate_str,
			format=pyoxigraph.RdfFormat.JSON_LD,
			to_graph=self.old_graph
		)

		self.store.bulk_load(
			input=new_rocrate_str,
			format=pyoxigraph.RdfFormat.JSON_LD,
			to_graph=self.new_graph
		)

	def difference_old_new(self):
		all_datasets = f"""
			CONSTRUCT {{
			?s ?p ?o .
			}}
			WHERE {{
			GRAPH <{self.old_graph.value}> {{
				?s <> ?o .
			}}
			FILTER (!isBlank(?s) && !isBlank(?o))
			
			GRAPH <{self.new_graph.value}> {{
				?s ?p ?o .
			}}
			}}
		"""
		return serialize_query(self.store.query(all_datasets))

