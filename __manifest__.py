{
	"name": "task module",
	"summary": "module created for task",
	"author": "Almas",
	"version": "17.0.1.0.0",
	"depends":["web"],
	"data":["views/test_views.xml",
			"security/groups.xml",
			"security/ir.model.access.csv"],
	"assets": {
	    "web.assets_backend": [
	        "task_addon/static/src/js/list_renderer.js",
	        "task_addon/static/src/xml/list_renderer_template.xml",
	    ],
	},
}