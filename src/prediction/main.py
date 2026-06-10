from evaluate_model import evaluate_model
from predict_risk import predict_risk
from train_model import train_model


def run_pipeline():
    train_model()
    evaluate_model()
    predict_risk()


if __name__ == "__main__":
    run_pipeline()
