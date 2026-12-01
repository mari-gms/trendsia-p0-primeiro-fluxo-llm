import gradio as gr

from organizer import organizar_atividade


interface = gr.Interface(
    fn=organizar_atividade,
    inputs=gr.Textbox(
        label="Enunciado da atividade",
        placeholder="Cole aqui as instruções da sua atividade acadêmica...",
        lines=8
    ),
    outputs=gr.Markdown(label="Atividade organizada"),
    title="Organizador de Atividades Acadêmicas",
    description=(
        "Transforme instruções acadêmicas em informações "
        "organizadas e um checklist."
    )
)


if __name__ == "__main__":
    interface.launch(
        server_name="0.0.0.0",
        server_port=8080
    )
